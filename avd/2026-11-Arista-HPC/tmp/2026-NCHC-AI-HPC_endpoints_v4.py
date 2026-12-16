#!/usr/bin/env python3
"""Convert endpoints.xlsx into AVD CONNECTED_ENDPOINTS format (access / trunk per endpoint.yml template).

v4: 新增選填欄 speed；改為只用標準函式庫（不需 openpyxl / PyYAML）。
"""
import argparse
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

REQUIRED = ["name", "rack", "endpoint", "switch_ports", "switches", "vlan", "mode"]
OPTIONAL = ["native_vlan", "speed"]

M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


class FlowList(list):
    pass


# ---------- xlsx（標準函式庫） ----------

def _col_index(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group():
        n = n * 26 + ord(ch) - 64
    return n - 1


def _sheet_path(z):
    """取第一個工作表（等同 openpyxl 的 active 預設值）"""
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    first = wb.find(f"{M}sheets/{M}sheet")
    rid = first.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    for r in rels:
        if r.get("Id") == rid:
            target = r.get("Target").lstrip("/")
            return target if target.startswith("xl/") else "xl/" + target
    return "xl/worksheets/sheet1.xml"


def read_rows(xlsx):
    """回傳 [(列號, [儲存格值...])]，數字儲存格轉成 int/float，文字為 str，空白為 None"""
    with zipfile.ZipFile(xlsx) as z:
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(M + "si"):
                ss.append("".join(t.text or "" for t in si.iter(M + "t")))
        sheet = ET.fromstring(z.read(_sheet_path(z)))
    rows = []
    for row in sheet.iter(M + "row"):
        cells = {}
        for c in row.findall(M + "c"):
            t, v = c.get("t"), c.find(M + "v")
            if t == "inlineStr":
                isv = c.find(M + "is")
                val = "".join(x.text or "" for x in isv.iter(M + "t")) if isv is not None else None
            elif v is None or v.text is None:
                val = None
            elif t == "s":
                val = ss[int(v.text)]
            elif t in ("str", "e"):
                val = v.text
            elif t == "b":
                val = v.text == "1"
            else:
                f = float(v.text)
                val = int(f) if f.is_integer() else f
            cells[_col_index(c.get("r"))] = val
        width = max(cells) + 1 if cells else 0
        rows.append((int(row.get("r")), [cells.get(i) for i in range(width)]))
    return rows


# ---------- 轉換邏輯（與 v3 相同） ----------

def is_blank(v):
    return v is None or str(v).strip() == ""


def split(value):
    return [p.strip() for p in str(value).split(",") if p.strip()]


def fmt_rack(value):
    s = str(value).strip()
    if isinstance(value, (int, float)) or s.isdigit():
        return f"Rack-{int(float(s)):02d}"
    return s


def fmt_vlans(value):
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value.strip() if isinstance(value, str) else value


def parse_vlan_id(value):
    try:
        f = float(str(value).strip())
    except ValueError:
        return None
    if not f.is_integer() or not 1 <= int(f) <= 4094:
        return None
    return int(f)


def build(xlsx):
    rows = read_rows(xlsx)
    header_row, cols = None, {}
    for rnum, row in rows:
        names = {str(v).strip(): i for i, v in enumerate(row) if v is not None}
        if all(k in names for k in REQUIRED):
            header_row, cols = rnum, names
            break
    if header_row is None:
        sys.exit(f"ERROR: header row with {REQUIRED} not found in {xlsx}")

    servers, errors, seen = [], [], set()
    for rownum, row in rows:
        if rownum <= header_row:
            continue
        val = {k: (row[i] if i < len(row) else None) for k, i in cols.items()}
        for k in OPTIONAL:
            val.setdefault(k, None)
        if all(is_blank(val[k]) for k in REQUIRED + OPTIONAL):
            continue
        missing = [k for k in REQUIRED if is_blank(val[k])]
        if missing:
            errors.append(f"row {rownum}: empty field(s) {missing}")
            continue

        name = str(val["name"]).strip()
        if name in seen:
            errors.append(f"row {rownum}: duplicate name '{name}'")
        seen.add(name)

        endpoints, switches, ports = split(val["endpoint"]), split(val["switches"]), split(val["switch_ports"])
        if len(ports) == 1:
            ports = ports * len(switches)
        if not (len(endpoints) == len(ports) == len(switches)):
            errors.append(f"row {rownum}: count mismatch endpoint={len(endpoints)} "
                          f"switch_ports={len(ports)} switches={len(switches)}")

        mode = str(val["mode"]).strip().lower()
        adapter = {
            "endpoint_ports": FlowList(endpoints),
            "switch_ports": FlowList(ports),
            "switches": FlowList(switches),
            "vlans": fmt_vlans(val["vlan"]),
        }
        speed = None if is_blank(val["speed"]) else str(val["speed"]).strip()
        if mode == "access":
            if not is_blank(val["native_vlan"]):
                print(f"WARNING: row {rownum}: native_vlan '{val['native_vlan']}' ignored for access port",
                      file=sys.stderr)
            if speed:
                adapter["speed"] = speed
            adapter["mode"] = "access"
            adapter["port_channel"] = {"mode": "active"}
        elif mode == "trunk":
            if not is_blank(val["native_vlan"]):
                nv = parse_vlan_id(val["native_vlan"])
                if nv is None:
                    errors.append(f"row {rownum}: invalid native_vlan '{val['native_vlan']}' (must be 1-4094)")
                else:
                    adapter["native_vlan"] = nv
            if speed:
                adapter["speed"] = speed
            adapter["mode"] = "trunk"
            adapter["port_channel"] = {"mode": "active", "lacp_fallback": {"mode": "static"}}
        else:
            errors.append(f"row {rownum}: unsupported mode '{val['mode']}' (must be access or trunk)")
            continue

        servers.append({"name": name, "rack": fmt_rack(val["rack"]), "adapters": [adapter]})

    if errors:
        sys.exit("ERROR:\n  " + "\n  ".join(errors))
    return {"servers": servers}


# ---------- YAML 輸出（標準函式庫） ----------

_RESERVED = {"", "~", "null", "true", "false", "yes", "no", "on", "off", "y", "n"}


def scalar(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    s = str(v)
    needs_quote = (
        s.lower() in _RESERVED
        or s != s.strip()
        or re.match(r"^[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?$", s)
        or s[0] in "!&*[]{}|>'\"%@`#,?-:"
        or ": " in s or " #" in s or s.endswith(":")
    )
    return "'" + s.replace("'", "''") + "'" if needs_quote else s


def emit(obj, indent=0):
    pad = " " * indent
    lines = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, FlowList):
                lines.append(f"{pad}{k}: [{', '.join(scalar(x) for x in v)}]")
            elif isinstance(v, dict):
                lines.append(f"{pad}{k}:")
                lines += emit(v, indent + 2)
            elif isinstance(v, list):
                lines.append(f"{pad}{k}:")
                lines += emit(v, indent + 2)
            else:
                lines.append(f"{pad}{k}: {scalar(v)}")
    elif isinstance(obj, list):
        for item in obj:
            sub = emit(item, indent + 2)
            sub[0] = pad + "- " + sub[0].lstrip()
            lines += sub
    return lines


def to_yaml(data):
    return "---\n" + "\n".join(emit(data)) + "\n"


def next_free(path):
    p = Path(path)
    stem, n = p.stem, None
    if "_v" in stem and stem.rsplit("_v", 1)[1].isdigit():
        base, n = stem.rsplit("_v", 1)[0], int(stem.rsplit("_v", 1)[1])
    while p.exists():
        if n is None:
            sys.exit(f"ERROR: {p} exists; refusing to overwrite")
        n += 1
        p = p.with_name(f"{base}_v{n}{p.suffix}")
    return p


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", default="endpoints.xlsx")
    ap.add_argument("--output", default="2026-NCHC-AI-HPC_Endpoints_v1.yml")
    ap.add_argument("--dry-run", action="store_true", help="print to stdout only")
    args = ap.parse_args()

    if not Path(args.input).is_file():
        sys.exit(f"ERROR: file not found: {args.input}")
    text = to_yaml(build(args.input))
    if args.dry_run:
        print(text, end="")
        return
    out = next_free(args.output)
    out.write_text(text)
    print(f"wrote: {out}")


if __name__ == "__main__":
    main()
