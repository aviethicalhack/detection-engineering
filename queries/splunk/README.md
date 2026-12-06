# Splunk Detection Queries

## Suspicious PowerShell Execution – V2

### Purpose
Detects suspicious PowerShell process execution involving encoded commands or common execution-evasion options.

### Source Sigma Rule
- File: `sigma/windows/proc_suspicious_powershell_v2.yml`
- Rule: Suspicious PowerShell Execution with Encoded Command and Evasion Option
- MITRE ATT&CK: T1059.001 – PowerShell
- Severity: Medium

### Converted Query
- File: `suspicious_powershell_v2.spl`
- Target: Splunk SPL
- Conversion tool: pySigma CLI
- Pipeline: `splunk_windows`

### Validation
- Sigma CLI syntax validation: Passed
- Python test harness: 12/12 tests passed
- Real Sysmon-observed encoded PowerShell test: Passed
- Splunk SPL conversion: Successfully generated
- Live Splunk execution: Not yet performed

### Important Note
The query was generated from the Sigma rule using pySigma. It has not yet been executed against a live Splunk environment. The Python test harness validates a simplified implementation of the detection logic and is not a substitute for live Splunk testing.
