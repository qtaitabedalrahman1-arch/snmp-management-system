# snmp-management-system

Python implementation for an SNMP assignment focused on querying and managing network device telemetry, scoped to the Python script (`assig2.py`) in this repository.

## Assignment Context
This repository corresponds to **Part 1 – SNMP** of a computer networks assignment, which defines two main functional views:
- **System Group View:** Querying MIB-II System Group objects (excluding `sysServices`), with read/write community support conceptually intended for updating `sysContact`, `sysName`, and `sysLocation`.
- **TCP Group Statistics View:** Polling TCP group statistics under `1.3.6.1.2.1.6.X` (`X` from `1` to `15`, excluding the TCP connection table at `.13`), mapped to their MIB-II object names.

## Repository Scope
- `assig2.py`: Python script containing the submitted SNMP implementation for this repository.
- Auxiliary web/PHP files (such as `assig2_web.php`) are intentionally excluded via `.gitignore` so this repository reflects only the Python component.

## How It Was Built
- Built in Python for coursework experimentation with SNMP OIDs, structured output, and repeatable command-line execution.
- Designed to keep object-name mappings and polling logic clear and easy to inspect.

## Prerequisites
- Python 3.x
- Network reachability to the target SNMP agent (and appropriate SNMPv2c community permissions where applicable)
- Any Python packages imported by `assig2.py`

## Usage
```bash
python assig2.py
```

## Security Note
Misconfigured SNMP deployments—such as default or weak community strings (e.g., `public`/`private` in SNMPv1/v2c) or missing IP/ACL filtering on UDP port `161`—can allow unauthorized parties to query device telemetry or modify writable system objects using only the agent's IP address. Use this script strictly in authorized lab or assessment environments, and prefer SNMPv3 with authentication and encryption in production.

python assig2.py

