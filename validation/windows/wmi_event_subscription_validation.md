# WMI Event Subscription Persistence Detection Validation

## 1. Overview

**Detection Name:** Windows WMI Event Subscription Creation
**MITRE ATT&CK:** T1546.003 - Windows Management Instrumentation Event Subscription
**Telemetry Source:** Microsoft Sysmon Operational Log
**Event IDs:** 19, 20, 21
**Severity:** Medium
**Status:** Validated in local lab environment

## 2. Detection Objective

Detect the creation of Windows WMI event subscriptions, including event filters, event consumers, and filter-to-consumer bindings. These components can be abused to establish persistence on Windows systems.

## 3. Telemetry Validation

WMI monitoring was enabled through the Sysmon configuration file:

`sysmon/configs/wmi_monitoring.xml`

The following activities were generated using temporary lab objects:

| Sysmon Event ID | Activity | Result |
|---|---|---|
| 19 | WMI Event Filter Creation | Detected |
| 20 | WMI Event Consumer Creation | Detected |
| 21 | WMI Filter-to-Consumer Binding Creation | Detected |

All three events were successfully observed in the Sysmon Operational log.

The temporary WMI subscription objects were subsequently removed, and their removal was verified.

## 4. Sigma Rule Validation

**Rule File:** `sigma/windows/win_wmi_event_subscription.yml`

Sigma CLI validation results:

- Rule errors: 0
- Condition errors: 0
- Validation issues: 0

The rule detects Sysmon Event IDs 19, 20, and 21.

## 5. Synthetic Test Validation

**Dataset:** `datasets/wmi_event_subscription_test_events.json`
**Test Script:** `scripts/test_wmi_event_subscription_sigma.py`

Eight synthetic test cases were executed.

| Test Category | Test Cases | Result |
|---|---:|---|
| Matching WMI events | 4 | Passed |
| Unrelated events | 4 | Passed |
| **Total** | **8** | **8/8 passed** |

The Python test script validates Event ID matching logic. It is not a full Sigma runtime evaluation.

## 6. Splunk Integration

**SPL File:** `queries/splunk/win_wmi_event_subscription.spl`

The Sigma rule was successfully converted using the Splunk backend and Windows processing pipeline.

Generated detection condition:

`EventCode IN (19, 20, 21)`

The SPL query classifies WMI filter, consumer, and binding activity and displays relevant investigation fields.

Live Splunk execution has not been performed. Index, sourcetype, and field mappings may require environment-specific adjustments.

## 7. False Positive Considerations

Legitimate WMI subscriptions may be created by:

- Windows management components.
- Enterprise monitoring solutions.
- Administrative automation tools.
- Approved software and system management applications.

Investigate the creator account, consumer command, WMI query, process context, and associated system activity before determining whether an event is malicious.

## 8. Limitations

- Event ID matching alone does not establish malicious intent.
- Legitimate administrative activity may trigger the detection.
- Synthetic tests validate the implemented Event ID matching logic only.
- Live Splunk execution and field mapping remain unverified.
- Additional investigation is required to determine whether a WMI subscription represents malicious persistence.

## 9. Conclusion

The WMI Event Subscription detection was validated in a local Windows lab environment. Sysmon successfully captured Events 19, 20, and 21 during controlled testing.

The Sigma rule passed CLI validation, and all eight synthetic test cases passed. Splunk query conversion was successful.

The detection is ready for further testing and tuning in an operational SIEM environment.
