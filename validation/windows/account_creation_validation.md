# Windows Account Creation Detection Validation

## 1. Overview

**Detection Name:** Windows Local User Account Creation
**MITRE ATT&CK:** T1136.001 - Create Account: Local Account
**Telemetry Source:** Windows Security Event Log
**Event ID:** 4720
**Severity:** Medium
**Status:** Validated in local lab environment

## 2. Detection Objective

Detect the creation of local Windows user accounts using Security Event ID 4720.

Account creation can be associated with legitimate administration or
unauthorized persistence activity.

## 3. Telemetry Validation

User Account Management auditing was enabled with Success auditing.

A temporary lab account was created to generate Security Event ID 4720.

The event was successfully observed in the Windows Security log.

The temporary lab account was subsequently removed, and its removal
was verified.

## 4. Sigma Rule Validation

**Rule File:** sigma/windows/win_account_creation.yml

Sigma CLI validation results:

- Rule errors: 0
- Condition errors: 0
- Validation issues: 0

The rule detects Security Event ID 4720.

## 5. Synthetic Test Validation

**Dataset:** datasets/account_creation_test_events.json

**Test Script:** scripts/test_account_creation_sigma.py

Eight synthetic test cases were executed.

| Test Category | Test Cases | Result |
|---|---:|---|
| Matching account creation events | 4 | Passed |
| Unrelated account events | 4 | Passed |
| Total | 8 | 8/8 passed |

The Python test script validates Event ID matching logic.
It is not a full Sigma runtime evaluation.

## 6. Splunk Integration

**SPL File:** queries/splunk/win_account_creation.spl

The Sigma rule was successfully converted using the Splunk backend
and Windows processing pipeline.

Generated detection condition:

`source="WinEventLog:Security" EventCode=4720`

Live Splunk execution has not been performed.
Index, source and field mappings may require environment-specific adjustments.

## 7. False Positive Considerations

Legitimate account creation may occur through:

- Administrator activity.
- Approved user provisioning.
- IT support operations.
- Software or system administration.

Investigate the account creator, target account, group membership
and surrounding activity before determining whether an event is malicious.

## 8. Limitations

- Event ID 4720 alone does not establish malicious intent.
- Legitimate account provisioning may trigger the detection.
- Synthetic tests validate Event ID matching logic only.
- Live Splunk execution has not been performed.
- Additional investigation is required to establish suspicious activity.

## 9. Conclusion

Windows Account Creation detection was validated in a local Windows lab.

Security Event ID 4720 was successfully captured during controlled testing.
The Sigma rule passed CLI validation, and all eight synthetic test cases passed.

Splunk query conversion was successful.
Further testing and tuning are recommended in an operational SIEM environment.
