#!/usr/bin/env python3
"""Print a Homefolder link that requests a token for the coach. Standard library only."""
import argparse
import base64
import json

REQUEST_URL = "https://homefolder.ai/dashboard/permissions/request?request=template."
READ_OPERATIONS = ["list", "describe", "read"]
FULL_OPERATIONS = ["list", "describe", "read", "create", "update", "delete", "manage_folder"]


def grants(prefix):
    return [
        {"folder": prefix, "scope": "subtree", "operations": READ_OPERATIONS},
        {"folder": f"{prefix}/coach", "scope": "subtree", "operations": FULL_OPERATIONS},
    ]


def link(prefix="fitness"):
    payload = {"name": "Open Fitness Coach", "grants": grants(prefix)}
    encoded = base64.urlsafe_b64encode(json.dumps(payload, separators=(",", ":")).encode())
    return REQUEST_URL + encoded.decode().rstrip("=")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", default="fitness", help="parent folder of fitness data (default: fitness)")
    print(link(parser.parse_args().prefix))


if __name__ == "__main__":
    main()
