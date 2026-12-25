# LogPulse

**SOC analytics · Python 3.10+ · Standard library only**

Summarize local JSONL authentication events and flag repeated failed sign-ins.

## Quick start

From this project directory:

```bash
python tool.py examples/auth.jsonl --threshold 3
```

Review patterns as leads; a flag is not proof of compromise.

## Verify the project

```bash
python -m unittest discover -v
```

## Scope and limitations

This is an educational, offline defensive security utility. Process files you own
or are authorized to analyze. It does not send data to external services, perform
live reconnaissance, or automatically remediate production systems. Use human
review and appropriate organizational controls before relying on findings.
