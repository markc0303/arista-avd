# 📊 ANTA Report <a id="anta-report"></a>

**Table of Contents:**

- [ANTA Report](#anta-report)
  - [Test Results Summary](#test-results-summary)
    - [Summary Totals](#summary-totals)
    - [Summary Totals Device Under Test](#summary-totals-device-under-test)
    - [Summary Totals Per Category](#summary-totals-per-category)
  - [Test Results](#test-results)

## 📉 Test Results Summary <a id="test-results-summary"></a>

>💡 **Note:** This report was generated with **Expanded Results** enabled. The summary sections below aggregate results at the test level, so individual checks (atomic results) are not counted in these totals.

### 🔢 Summary Totals <a id="summary-totals"></a>

| Total Tests | ✅&nbsp;Success | ⏭️&nbsp;Skipped | ❌&nbsp;Failure | ❗&nbsp;Error |
| :- | :- | :- | :- | :- |
| 4 | 4 | 0 | 0 | 0 |

### 🔌 Summary Totals Device Under Test <a id="summary-totals-device-under-test"></a>

| Device | Total Tests | ✅&nbsp;Success | ⏭️&nbsp;Skipped | ❌&nbsp;Failure | ❗&nbsp;Error | Categories Skipped | Categories Failed |
| :- | :- | :- | :- | :- | :- | :- | :- |
| **dc1-spine1** | 1 | 1 | 0 | 0 | 0 | - | - |
| **dc1-spine2** | 1 | 1 | 0 | 0 | 0 | - | - |
| **dc2-spine1** | 1 | 1 | 0 | 0 | 0 | - | - |
| **dc2-spine2** | 1 | 1 | 0 | 0 | 0 | - | - |

### 🗂️ Summary Totals Per Category <a id="summary-totals-per-category"></a>

| Test Category | Total Tests | ✅&nbsp;Success | ⏭️&nbsp;Skipped | ❌&nbsp;Failure | ❗&nbsp;Error |
| :- | :- | :- | :- | :- | :- |
| **Reachability** | 4 | 4 | 0 | 0 | 0 |

## 🧪 Test Results <a id="test-results"></a>

| Device | Categories | Test | Description | Result | Messages |
| :- | :- | :- | :- | :- | :- |
| dc1-spine1 | Reachability | VerifyReachability | Verify Loopback0 reachability to spine/peer loopbacks | ✅&nbsp;Success | All&nbsp;5&nbsp;checks&nbsp;passed |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.101.4 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.101.5 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.101.6 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.101.7 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;└──&nbsp;Destination 10.255.101.8 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| dc1-spine2 | Reachability | VerifyReachability | Verify Loopback0 reachability to spine/peer loopbacks | ✅&nbsp;Success | All&nbsp;5&nbsp;checks&nbsp;passed |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.101.4 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.101.5 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.101.6 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.101.7 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;└──&nbsp;Destination 10.255.101.8 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| dc2-spine1 | Reachability | VerifyReachability | Verify Loopback0 reachability to spine/peer loopbacks | ✅&nbsp;Success | All&nbsp;5&nbsp;checks&nbsp;passed |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.201.4 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.201.5 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.201.6 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.201.7 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;└──&nbsp;Destination 10.255.201.8 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| dc2-spine2 | Reachability | VerifyReachability | Verify Loopback0 reachability to spine/peer loopbacks | ✅&nbsp;Success | All&nbsp;5&nbsp;checks&nbsp;passed |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.201.4 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.201.5 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.201.6 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;├──&nbsp;Destination 10.255.201.7 from Loopback0 in VRF default | ✅&nbsp;Success | - |
| | | | &nbsp;&nbsp;└──&nbsp;Destination 10.255.201.8 from Loopback0 in VRF default | ✅&nbsp;Success | - |
