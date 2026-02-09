#!/usr/bin/env python3
import os
import sys

POSTS_DIR = os.path.join(os.path.dirname(__file__), '..', '_posts')

def process_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    if not lines:
        return False

    # Find YAML front matter between first two lines of '---'
    if lines[0].strip() != '---':
        return False

    # find end of front matter
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            end_idx = i
            break

    if end_idx is None:
        return False

    # Check if itemtype already present in front matter
    front = lines[1:end_idx]
    for l in front:
        if l.strip().startswith('itemtype:'):
            return False

    # Insert itemtype after the header start (as second line)
    new_lines = []
    new_lines.extend(lines[:1])
    new_lines.append('itemtype: post\n')
    new_lines.extend(lines[1:])

    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)

    return True

def main():
    posted = []
    failed = []
    if not os.path.isdir(POSTS_DIR):
        print('Posts directory not found:', POSTS_DIR, file=sys.stderr)
        sys.exit(1)

    for fname in os.listdir(POSTS_DIR):
        if not fname.lower().endswith('.md'):
            continue
        path = os.path.join(POSTS_DIR, fname)
        try:
            changed = process_file(path)
            if changed:
                posted.append(fname)
        except Exception as e:
            failed.append((fname, str(e)))

    print('Updated files:')
    for p in posted:
        print('  -', p)
    if failed:
        print('\nFailed:')
        for f, err in failed:
            print('  -', f, err)

if __name__ == '__main__':
    main()
