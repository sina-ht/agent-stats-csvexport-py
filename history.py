#!/usr/bin/env python
# SPDX-License-Identifier: GPL-2.0-only
# history.py -- retrieve your history from agent-stats and write in csv file.
# Copyright(C) 2025-2026 by Hiroshi Takekawa
#
# Tested with:
#   python: 3.11.13
#   requests: 2.31.0

import os
import json
import argparse
import requests

# Path of the directory containing this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Output file
FILENAME = os.path.join(BASE_DIR, "history.csv")

# API key – replace with your real key
API_KEY = "key-here"

# Request headers
HEADERS = {
    "AS-Key": API_KEY
}

# Global version variable
__version__ = "20260310"

# Argument parsing
parser = argparse.ArgumentParser(description="Export history from agent-stats.")
parser.add_argument(
    "-d",
    "--delimiter",
    default="\t",
    help="Field delimiter for the output CSV. Defaults to tab."
)
parser.add_argument(
    "-V",
    "--version",
    action="store_true",
    help="Show program version and exit."
)
args = parser.parse_args()

if args.version:
    print(f"{__version__}")
    exit()

DELIMITER = args.delimiter

# Fetch history data
url = "https://api.agent-stats.com/history"
response = requests.get(url, headers=HEADERS)
response.raise_for_status()
data = response.json()  # this should be a list of dicts

# Determine all unique keys (columns)
keys = []
for entry in data:
    for key in entry.keys():
        if key not in keys:
            keys.append(key)

# Build CSV rows
csv_rows = []

def maybe_quote(field: str) -> str:
    """Wrap the field in double quotes if it contains DELIMITER or '\"'."""
    if not field:
        return ""
    if DELIMITER in field or '"' in field:
        return f'"{field}"'
    return field

# Header row
csv_rows.append(DELIMITER.join(keys))

# Data rows
for entry in data:
    row = [maybe_quote(str(entry.get(k, ""))) for k in keys]
    csv_rows.append(DELIMITER.join(row))

# Write to file
with open(FILENAME, "w", encoding="utf-8") as f:
    f.write("\n".join(csv_rows))

print(f"History exported to {FILENAME}")
