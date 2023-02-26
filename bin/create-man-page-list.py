#!/usr/bin/env python3
'''\
Usage:

create-man-page-list.py
'''

# Imports

import glob
import json
import os
import os.path
import re
import sys

# Functions

def exit_err(msg=None):
    if msg: print(msg, file=sys.stderr)
    print(__doc__, file=sys.stderr)
    sys.exit(1)

def main():
    manpage_path = os.path.join(os.path.dirname(__file__), '..', 'site', 'docs', 'man-pages')
    this_path = os.path.join('_bin', os.path.basename(__file__))
    os.chdir(manpage_path)

    manpage_files = glob.glob('*.html')
    manpage_files.sort()

    # Write out our Astro list

    manpages = []
    for fname in manpage_files:
        print(('Found ' + fname))
        with open(fname, 'r') as mpf:
            name = os.path.splitext(os.path.basename(fname))[0]
            mp_re = re.compile(f'<p>{name} - (.*)</p>')
            for line in mpf:
                line = line.strip()
                m = mp_re.match(line)
                if m:
                    description = m.group(1)
                    if not description.endswith('.'):
                        description += '.'
                    manpages.append({'name': name, 'file_name': fname, 'description': description})
                    break

    astro_manpages_path = os.path.join(os.path.dirname(__file__), '..', 'src', 'components', 'ManPages')
    with open(os.path.join(astro_manpages_path, 'ManPages.json'), 'w') as astro_manpage_list_f:
        json.dump(manpages, astro_manpage_list_f, indent=2)

if __name__ == '__main__':
    main()
