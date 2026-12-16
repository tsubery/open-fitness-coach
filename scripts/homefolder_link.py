#!/usr/bin/env python3
"""Print a Homefolder link that requests a token for the coach. Standard library only."""
import argparse
import json
from urllib.parse import urlencode

REQUEST_URL = "https://homefolder.ai/dashboard/permissions/request?"
READ_OPERATIONS = ["list", "describe", "read"]
FULL_OPERATIONS = ["list", "describe", "read", "create", "update", "delete", "manage_folder"]


def authorization_details(prefix):
    return [
        {"type": "homefolder_folder", "folder": prefix, "subtree": True, "actions": READ_OPERATIONS},
        {"type": "homefolder_folder", "folder": f"{prefix}/coach", "subtree": True, "actions": FULL_OPERATIONS},
    ]


def link(prefix="fitness"):
    details = json.dumps(authorization_details(prefix), separators=(",", ":"))
    return REQUEST_URL + urlencode({"name": "Open Fitness Coach", "authorization_details": details})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", default="fitness", help="parent folder of fitness data (default: fitness)")
    print(link(parser.parse_args().prefix))


if __name__ == "__main__":
    main()
