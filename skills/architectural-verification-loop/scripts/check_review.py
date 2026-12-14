#!/usr/bin/env python3
"""Check review record completeness; never a geometric certification or image analysis."""
import argparse
import json
import re
from pathlib import Path

CATEGORIES = {'boundary', 'units_orientation', 'blocks', 'access', 'ramps',
              'levels', 'site_registration', 'program', 'presentation'}
STATUSES = {'pass', 'fail', 'unknown', 'not_applicable'}
EVIDENCE = {'confirmed', 'derived', 'proposed', 'unknown', 'conflicting'}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def validate(record):
    errors, blockers, limitations = [], [], []
    if not isinstance(record, dict):
        return {'record_valid': False, 'errors': ['Record must be an object.'],
                'review_gate': 'invalid_record', 'geometry_certified': False}
    for key in ('project', 'revision', 'requested_output', 'scope'):
        if not nonempty(record.get(key)):
            errors.append(f'Missing {key}.')
    if record.get('stage') not in ('pre_generation', 'post_generation'):
        errors.append('stage must be pre_generation or post_generation.')
    for name in ('sources', 'artifacts'):
        values = record.get(name)
        if not isinstance(values, list) or not values:
            errors.append(f'{name} must be a nonempty list.')
            continue
        identifiers = set()
        for item in values:
            if not isinstance(item, dict):
                errors.append(f'Invalid {name} entry.')
                continue
            ident = item.get('id')
            if not nonempty(ident):
                errors.append(f'Missing ID in {name}.')
            elif ident in identifiers:
                errors.append(f'Duplicate {name} ID: {ident}.')
            else:
                identifiers.add(ident)
            if not nonempty(item.get('file')) or not re.fullmatch(r'[0-9a-fA-F]{64}', str(item.get('sha256', ''))):
                errors.append(f'{name} {ident}: require file and SHA-256.')
    checks = record.get('checks')
    if not isinstance(checks, list) or not checks:
        errors.append('checks must be a nonempty list.')
        checks = []
    seen, ids = set(), set()
    for check in checks:
        if not isinstance(check, dict):
            errors.append('Invalid check entry.')
            continue
        ident = check.get('id')
        if not nonempty(ident):
            errors.append('Check without ID.')
            ident = '(missing ID)'
        elif ident in ids:
            errors.append(f'Duplicate check ID: {ident}.')
        else:
            ids.add(ident)
        category = check.get('category')
        if category not in CATEGORIES:
            errors.append(f'{ident}: invalid category.')
        else:
            seen.add(category)
        for key in ('expected', 'observed', 'source_ref', 'artifact_ref', 'method'):
            if not nonempty(check.get(key)):
                errors.append(f'{ident}: missing {key}.')
        critical = check.get('critical')
        if not isinstance(critical, bool):
            errors.append(f'{ident}: critical must be boolean.')
        if check.get('evidence_state') not in EVIDENCE:
            errors.append(f'{ident}: invalid evidence_state.')
        status = check.get('status')
        if status not in STATUSES:
            errors.append(f'{ident}: invalid status.')
        if status == 'pass' and check.get('evidence_state') not in ('confirmed', 'derived'):
            errors.append(f'{ident}: pass requires confirmed/derived evidence.')
        if status in ('unknown', 'not_applicable') and not nonempty(check.get('reason')):
            errors.append(f'{ident}: {status} requires reason.')
        if status == 'fail' and not nonempty(check.get('correction')):
            errors.append(f'{ident}: fail requires correction.')
        if status == 'fail' or (critical is True and status == 'unknown'):
            blockers.append(ident)
        elif status == 'unknown':
            limitations.append(ident)
    if CATEGORIES - seen:
        errors.append('Missing categories: ' + ', '.join(sorted(CATEGORIES - seen)))
    gate = ('invalid_record' if errors else 'blocked' if blockers else
            'review_complete_with_limits' if limitations else 'review_complete')
    return {'record_valid': not errors, 'errors': errors, 'review_gate': gate,
            'blockers': blockers, 'limitations': limitations, 'geometry_certified': False,
            'notice': 'Checks only the supplied review record. Does not read drawings, verify evidence, or certify correctness.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('record')
    args = parser.parse_args()
    try:
        result = validate(json.loads(Path(args.record).read_text(encoding='utf-8')))
    except Exception as error:
        print(json.dumps({'record_valid': False, 'review_gate': 'invalid_record',
                          'errors': [str(error)], 'geometry_certified': False}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 2 if not result['record_valid'] else 1 if result['blockers'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
