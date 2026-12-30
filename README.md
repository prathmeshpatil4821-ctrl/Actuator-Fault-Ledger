# Actuator Fault Ledger

Count historical fault events in made-up CSV records. This is an offline dictionary exercise, not a robot controller or a maintenance diagnostic.

**How it works:** Read the two CSV columns, add one to a dictionary entry for each FAULT record, then print nonzero counts in sorted label order.

Save the following fictional data as `example.csv`:
```csv
actuator,status
A1,FAULT
A2,OK
A1,FAULT
A3,FAULT
```
Run in a terminal (Command Prompt on Windows or a Unix shell):
```sh
python ledger.py < example.csv
```
Output:
```text
A1: 2
A3: 1
```
No third-party packages needed. A header-only CSV prints `No faults`.
