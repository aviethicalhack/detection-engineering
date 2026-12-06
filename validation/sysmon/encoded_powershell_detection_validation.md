# Encoded PowerShell Detection Validation

## 1. Objective
Validate Sigma V2 detection logic against a controlled encoded PowerShell execution captured through Sysmon Event ID 1.

## 2. Test Environment
- Operating System: Windows
- Telemetry Source: Sysmon
- Event ID: 1 - Process Creation
- Detection Rule: proc_suspicious_powershell_v2.yml
- Testing Framework: Python
- SIEM Query Target: Splunk SPL

## 3. Test Scenario
A harmless encoded PowerShell command was executed to generate controlled process creation telemetry.

Test command:
`powershell.exe -NoProfile -EncodedCommand <REDACTED_BASE64>`

Expected output: `Encoded PowerShell Lab Test`

The command only printed a harmless test message.

## 4. Sysmon Telemetry Observations
Sysmon successfully recorded the controlled execution.

Observed fields:
- Event ID: 1
- Image: Windows PowerShell executable
- Command-line indicators: -NoProfile, -EncodedCommand
- Integrity Level: High
- Parent Process: VS Code integrated PowerShell terminal

Sensitive host information, usernames, process identifiers, GUIDs and hashes are excluded.

## 5. Sigma Detection Logic
The V2 rule checks for:
- PowerShell executable (powershell.exe or pwsh.exe)
- Encoded command indicators
- Common execution-evasion options

Detection condition:

`selection_powershell AND (selection_encoded OR selection_evasion)`

MITRE ATT&CK: T1059.001 - PowerShell.

## 6. Python Test Results

| Test ID | Scenario | Expected Result | Actual Result |
|---|---|---|---|
| T01 | Encoded PowerShell command | Match | Pass |
| T02 | NoProfile option | Match | Pass |
| T03 | Hidden window | Match | Pass |
| T04 | Execution policy bypass | Match | Pass |
| T05 | Ordinary PowerShell | No match | Pass |
| T06 | Non-PowerShell process | No match | Pass |
| T07 | Unrelated argument containing enc | No match | Pass |
| T08 | Encoded command option | Match | Pass |
| T09 | Single-letter encoded option | No match | Pass |
| T10 | Short encoded command option | Match | Pass |
| T11 | Abbreviated encoded command option | Match | Pass |
| T12 | Real Sysmon-observed encoded execution | Match | Pass |

**Final result: 12/12 tests passed.**

## 7. False-Positive Considerations
Encoded PowerShell is not inherently malicious. Legitimate administrators, software installers, monitoring tools and automation scripts may use encoded commands.

Parent process, user, command-line content, execution frequency and surrounding activity should be considered during investigation.

## 8. Validation Status
- Sysmon Event ID 1 collection: Successful
- Controlled encoded PowerShell execution: Successful
- Real Sysmon event captured: Successful
- Python detection harness: 12/12 passed
- Sigma CLI syntax validation: Passed
- Splunk SPL conversion: Successful
- Live Splunk execution: Not performed

**Limitation:** The Python harness implements a simplified version of the Sigma detection logic. It does not directly execute the Sigma rule against raw Sysmon events. Live Splunk execution has not been performed.

## 9. Conclusion
A controlled encoded PowerShell execution was successfully captured by Sysmon Event ID 1. Its command-line indicators matched the intended Sigma V2 detection conditions, and the corresponding Python test case passed.

The experiment demonstrates a repeatable workflow for collecting Windows telemetry, developing detection logic and validating test scenarios. It does not establish that malicious activity occurred.
