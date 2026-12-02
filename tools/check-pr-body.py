#!/usr/bin/env python3
"""Preserve the original PR-only CLI; new callers use check-publication.py."""

import importlib.util
from pathlib import Path
import sys


spec = importlib.util.spec_from_file_location('publication', Path(__file__).with_name('check-publication.py'))
publication = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publication)
TEMPLATE = publication.TEMPLATE
parse_body = publication.parse_body
validate = publication.validate


if __name__ == '__main__':
    sys.exit(publication.main(legacy=True))
