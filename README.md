# openHAB Shelly1 Toggle Client

A simple Python client that uses the `python-openhab` library to:

1. Read the current state of the openHAB switch item `Shelly_One`
2. Toggle it (`ON` -> `OFF`, `OFF` -> `ON`)

The script is in `openhab_toggle_switch.py` and targets `https://openhab.froidcoeur.net` by default.

## Requirements

- Python 3.9+
- Access to your openHAB REST API endpoint

## Set up a virtual environment

From this project directory:

```bash
cd /home/fraco/ws/openhab_api
python3 -m venv .venv
source .venv/bin/activate
```

Your shell prompt should show `(.venv)` when active.

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run the client

Default (uses `https://openhab.froidcoeur.net` and item `Shelly_One`):

```bash
python openhab_toggle_switch.py
```

Optional arguments:

```bash
python openhab_toggle_switch.py --base-url https://openhab.froidcoeur.net --item Shelly_One
```

## What output to expect

On success, you should see output similar to:

- `Current state of Shelly_One: ON`
- `Sent command to Shelly_One: OFF`

If the item state is not `ON` or `OFF` (for example `NULL`/`UNDEF`), the script exits with an error message and does not send a toggle command.
