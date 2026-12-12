# Server Report

A Python CLI script that reads server inventory data from `servers.json`, reports running/stopped counts, identifies servers missing an `owner` tag, and exports servers with CPU usage of 80% or higher to `report.csv`.

## How to Run

```bash
python3 inventory.py