#!/usr/bin/env python3
"""Validate LawCast issue, PR and release titles and bodies as data."""

import argparse
import json
from pathlib import Path
import re
import sys


TEMPLATE = Path(__file__).resolve().parents[1] / '.github/pull_request_template.md'
TEMPLATES = {
    'pr': TEMPLATE,
    'issue': TEMPLATE.parent / 'ISSUE_TEMPLATE/standard.md',
    'release': TEMPLATE.parent / 'release_template.md',
}
TITLE_TYPES = {
    'pr': 'feat|fix|docs|refactor|perf|test|build|ci|chore|revert',
    'issue': 'bug|feature|question|docs|maintenance',
}
TAG_PATTERN = r'(?:backend|frontend|semantic-search|frontend-mcp)-v(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)'
EMOJI_PATTERN = r'[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D\u20E3]'


def validate_title(title: str, kind: str, tag: str | None = None) -> list[str]:
    errors = []
    if title != title.strip() or not 1 <= len(title) <= 100 or len(title.splitlines()) != 1 or any(ord(char) < 32 or ord(char) == 127 for char in title):
        errors.append('Title must be a single trimmed line of 1 to 100 characters.')
    if re.search(EMOJI_PATTERN, title):
        errors.append('Emojis are not allowed in titles.')
    if kind == 'release':
        if not tag or not re.fullmatch(TAG_PATTERN, tag) or title != tag:
            errors.append('Release title must equal its service-vX.Y.Z tag.')
    else:
        breaking = '!?' if kind == 'pr' else ''
        pattern = rf'(?:{TITLE_TYPES[kind]})(?:\([a-z0-9][a-z0-9-]*\))?{breaking}: \S(?:.*\S)?'
        if not re.fullmatch(pattern, title):
            errors.append(f'Invalid {kind} title type/scope/summary format.')
        if title.rsplit(': ', 1)[-1].upper() in ('TODO', 'TBD', '작성 필요'):
            errors.append('Replace the title placeholder with a meaningful summary.')
    return errors


def parse_body(body: str) -> tuple[list[tuple[str, str]], list[str]]:
    body = re.sub(r'<!--.*?-->', '', body, flags=re.S).lstrip('\ufeff')
    sections: list[tuple[str, str]] = []
    errors: list[str] = []
    heading = None
    content: list[str] = []
    fence = ''
    for line in body.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if marker:
            token = marker.group(1)
            if not fence:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence) and not line[marker.end():].strip():
                fence = ''
            content.append(line)
            continue
        match = re.match(r'^ {0,3}(#{1,2})(?:\s+(.*))?$', line) if not fence else None
        if match:
            if heading is not None:
                sections.append((heading, '\n'.join(content)))
            elif any(part.strip() for part in content):
                errors.append('Content before the first section is not allowed.')
            if match.group(1) != '##':
                errors.append('Top-level titles are not allowed; use the template sections.')
            heading = (match.group(2) or '').strip()
            content = []
        else:
            content.append(line)
    if heading is not None:
        sections.append((heading, '\n'.join(content)))
    if fence:
        errors.append('Unclosed fenced code block.')
    return sections, errors


def validate(body: str, kind: str = 'pr') -> list[str]:
    template_text = TEMPLATES[kind].read_text(encoding='utf-8')
    template_text = re.sub(r'\A---\n.*?\n---\n', '', template_text, count=1, flags=re.S)
    template, _ = parse_body(template_text)
    sections, errors = parse_body(body)
    if re.search(EMOJI_PATTERN, body):
        errors.append('Emojis are not allowed in bodies.')
    headings = [heading for heading, _ in sections]
    if kind == 'pr':
        if not headings or headings[0] != '요약' or '검증' not in headings:
            errors.append('PR bodies must start with 요약 and include 검증.')
        if len(headings) != len(set(headings)):
            errors.append('Duplicate PR sections are not allowed.')
    elif headings != [heading for heading, _ in template]:
        errors.append(f'Section titles and order must exactly match the {kind} template.')
    for heading, content in sections:
        visible = content.strip()
        if not re.search(r'\w', visible):
            errors.append(f'Empty section: {heading}')
        if re.search(r'(?im)^\s*(?:[-*]\s+)?(?:작성 필요|TODO|TBD|N/A|없음|해당 없음)[.!]?\s*$', visible):
            errors.append(f'Unfilled placeholder or unexplained non-applicability: {heading}')
        if kind != 'pr' and re.search(r'^\s*[-*]\s+\[ \]', content, flags=re.M):
            errors.append(f'Unchecked checklist item: {heading}')
    if kind != 'pr':
        expected = [line.replace('[ ]', '[x]', 1) for line in template[-1][1].strip().splitlines()]
        if not sections or sections[-1][1].strip().splitlines() != expected:
            errors.append('Complete the exact template checklist; do not remove or rewrite items.')
    return errors


def main(legacy: bool = False) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--event-file', type=Path, help='GitHub event JSON')
    source.add_argument('body_file', type=Path, nargs='?', help='UTF-8 Markdown body')
    parser.add_argument('--kind', choices=TEMPLATES, default='pr')
    title_source = parser.add_mutually_exclusive_group()
    title_source.add_argument('--title')
    title_source.add_argument('--title-file', type=Path, help='UTF-8 saved title, with one optional final newline')
    parser.add_argument('--tag', help='Required for release validation')
    args = parser.parse_args()
    try:
        kind = args.kind
        title = args.title
        tag = args.tag
        if args.title_file:
            title = args.title_file.read_text(encoding='utf-8-sig').removesuffix('\n')
        if args.event_file:
            event = json.loads(args.event_file.read_text(encoding='utf-8'))
            key = next((key for key in ('pull_request', 'issue', 'release') if key in event), None)
            if not key:
                raise ValueError('Expected a PR, issue or release event.')
            kind = {'pull_request': 'pr', 'issue': 'issue', 'release': 'release'}[key]
            record = event[key]
            body = record.get('body') or ''
            title = record.get('name' if kind == 'release' else 'title')
            tag = record.get('tag_name') if kind == 'release' else None
        else:
            body = args.body_file.read_text(encoding='utf-8-sig')
        if not isinstance(body, str):
            raise ValueError('PR body must be a string.')
        errors = validate(body, kind)
        if title is not None or not legacy:
            if not isinstance(title, str):
                raise ValueError('A title or saved title file is required.')
            errors += validate_title(title, kind, tag)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f'{"PR body" if legacy else "Publication"}: ERROR: {error}', file=sys.stderr)
        return 2
    label = 'PR body' if legacy else 'Publication'
    if errors:
        for error in errors:
            print(f'{label}: FAIL: {error}')
        return 1
    print(f'{label}: PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
