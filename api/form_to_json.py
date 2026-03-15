"""
Converts an x-www-form-urlencoded string to JSON.

Usage:
    python form_to_json.py "key1=value1&key2=value2"
    echo "key1=value1&key2=value2" | python form_to_json.py

Duplicate keys (e.g. "tags=a&tags=b") are preserved as arrays.
"""

import json
import sys
from urllib.parse import parse_qs

# Accept input from argv if provided, otherwise read from stdin
input_str = sys.stdin.read().strip() if not sys.argv[1:] else sys.argv[1]

# Parse the URL-encoded string into a dict of lists
# keep_blank_values=True ensures keys like "foo=" produce {"foo": ""} instead of being dropped
parsed = parse_qs(input_str, keep_blank_values=True)
# parse_qs wraps every value in a list (e.g. {"name": ["John"]});
# unwrap single-element lists so "name" -> "John" instead of "name" -> ["John"],
# but keep multi-element lists intact for duplicate keys (e.g. "tags=a&tags=b" -> ["a", "b"])
result = {k: v[0] if len(v) == 1 else v for k, v in parsed.items()}

# Output as pretty-printed JSON
print(json.dumps(result, indent=2))
