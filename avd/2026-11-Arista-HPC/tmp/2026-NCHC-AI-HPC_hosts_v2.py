#!/usr/bin/env python3
"""Convert hosts.xlsx (columns: Node, mgmt) into the AVD Ansible inventory.yml."""
import argparse
import ipaddress
import re
import shutil
import sys
from pathlib import Path

import openpyxl
import yaml

# Hostname suffix -> group, e.g. n3-ethf-sp01, n3-ethf-lf01, n3-eths-lf01, n3-ethf-br01
ROLE_RE = re.compile(r"-(sp|lf|br)\d+$", re.IGNORECASE)
ROLE_GROUP = {"sp": "DC1_SPINES", "lf": "DC1_L3_LEAVES", "br": "DC1_L3_LEAVES"}
GROUPS = ("DC1_SPINES", "DC1_L3_LEAVES")


def die(msg):
    sys.exit(f"ERROR: {msg}")


def build(path):
    ws = openpyxl.load_workbook(path, data_only=True).active
    header_row, cols = None, {}
    for row in ws.iter_rows():
        names = {str(c.value).strip(): c.column - 1 for c in row if c.value is not None}
        if "Node" in names and "mgmt" in names:
            header_row, cols = row[0].row, names
            break
    if header_row is None:
        die(f"header row with 'Node' and 'mgmt' not found in {path}")

    groups = {g: {} for g in GROUPS}
    seen = set()
    for rownum, row in enumerate(ws.iter_rows(min_row=header_row + 1, values_only=True), header_row + 1):
        node = row[cols["Node"]] if cols["Node"] < len(row) else None
        if node is None or str(node).strip() == "":
            continue
        node = str(node).strip()
        if node in seen:
            die(f"row {rownum}: duplicate hostname '{node}'")
        seen.add(node)

        mgmt = row[cols["mgmt"]] if cols["mgmt"] < len(row) else None
        raw = str(mgmt).strip().split("/")[0] if mgmt is not None else ""
        try:
            ip = str(ipaddress.ip_address(raw))
        except ValueError:
            die(f"row {rownum}: invalid mgmt IP '{mgmt}' for {node}")

        m = ROLE_RE.search(node)
        if m is None:
            die(f"row {rownum}: cannot map '{node}' to a group (expects name ending in -spNN, -lfNN or -brNN)")
        group = ROLE_GROUP[m.group(1).lower()]
        groups[group][node] = {"ansible_host": ip}

    def grp(hosts):
        return {"hosts": hosts} if hosts else None

    return {
        "all": {
            "children": {
                "FABRIC": {
                    "children": {
                        "DC1": {
                            "children": {
                                "DC1_SPINES": grp(groups["DC1_SPINES"]),
                                "DC1_L3_LEAVES": grp(groups["DC1_L3_LEAVES"]),
                            }
                        }
                    }
                },
                "NETWORK_SERVICES": {"children": {"DC1_L3_LEAVES": None}},
                "CONNECTED_ENDPOINTS": {"children": {"DC1_L3_LEAVES": None}},
            }
        }
    }


class Dumper(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True

    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)


Dumper.add_representer(type(None), lambda d, _: d.represent_scalar("tag:yaml.org,2002:null", ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", default="hosts.xlsx")
    ap.add_argument("--output", default="inventory.yml")
    ap.add_argument("--dry-run", action="store_true", help="print to stdout only")
    args = ap.parse_args()

    if not Path(args.input).is_file():
        die(f"input file not found: {args.input}")
    text = "---\n" + yaml.dump(build(args.input), Dumper=Dumper, sort_keys=False, indent=2,
                                default_flow_style=False)
    if args.dry_run:
        print(text, end="")
        return
    out = Path(args.output)
    if out.exists():
        shutil.copy2(out, out.with_name(out.name + ".bak"))
        print(f"backup: {out}.bak")
    out.write_text(text)
    print(f"wrote: {out}")


if __name__ == "__main__":
    main()
