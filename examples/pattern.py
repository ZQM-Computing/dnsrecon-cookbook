#!/usr/bin/env python3
"""Flat-record pattern for a dnsrecon result line.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"type":"A","name":"host.example.test","address":"198.51.100.20"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"record_type": data["type"], "fqdn": data["name"], "value": data.get("address", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
