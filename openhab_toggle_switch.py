#!/usr/bin/env python3

import argparse
import sys

from openhab import OpenHAB


DEFAULT_BASE_URL = "https://openhab.froidcoeur.net"
DEFAULT_ITEM = "Shelly_One"


def _to_rest_url(base_url: str) -> str:
    normalized = base_url.rstrip("/")
    if normalized.endswith("/rest"):
        return normalized
    return f"{normalized}/rest"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read and toggle an openHAB switch item (default: Shelly_One)."
    )
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL, help="openHAB base URL")
    parser.add_argument("--item", default=DEFAULT_ITEM, help="Item name to toggle")
    args = parser.parse_args()

    rest_url = _to_rest_url(args.base_url)

    try:
        client = OpenHAB(rest_url)
        item = client.get_item(args.item)

        current_state = (
            str(item.state).strip().upper() if item.state is not None else "NULL"
        )
        print(f"Current state of {args.item}: {current_state}")

        if current_state == "ON":
            next_state = "OFF"
        elif current_state == "OFF":
            next_state = "ON"
        else:
            print(
                f"Cannot toggle item {args.item}: expected ON/OFF state but got '{current_state}'.",
                file=sys.stderr,
            )
            return 2

        item.command(next_state)
        print(f"Sent command to {args.item}: {next_state}")
        return 0

    except Exception as exc:
        print(f"Failed to access openHAB API: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
