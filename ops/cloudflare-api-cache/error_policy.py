#!/usr/bin/env python3
"""Append the shared error guard to a preserved current LawCast ruleset bundle."""
import argparse
import json
from pathlib import Path
from policy import error_response_rule, writable


def build(original):
    result = {phase: writable(original[phase]) for phase in ['request', 'response']}
    guard = error_response_rule()
    if any(item['ref'] == guard['ref'] for item in result['response']['rules']):
        raise ValueError('Error guard already exists; reconcile it explicitly')
    result['response']['rules'].append(guard)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('baseline', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(build(json.loads(args.baseline.read_text())), indent=2) + '\n')
