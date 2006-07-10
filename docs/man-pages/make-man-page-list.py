#!/usr/bin/env python
'''\
Usage:

make-man-page-list.py
'''

import sys
import os
import os.path
import re

mp_re = re.compile('<p>(.*) - (.*)</p>')

def exit_err(msg=None):
    if msg: print >>sys.stderr, msg
    print >>sys.stderr, __doc__
    sys.exit(1)

def main():
    path_pfx = os.path.dirname(sys.argv[0])
    pages = []

    fnames = os.listdir(path_pfx)
    for fname in fnames:
        if fname.endswith('.html'):
            pages.append(fname)

    pages.sort()
    for fname in pages:
        mpf = open(os.path.join(path_pfx, fname), 'r')
        for line in mpf:
            line = line.strip()
            if line == '<h1><a name="name">NAME</a></h1>':
                line = mpf.next().strip()

                m = mp_re.match(line)
                if m:
                    name = m.group(1)
                    desc = m.group(2)
                    
                    print '<li><a href="%s">%s</a> - %s' % (fname, name, desc)

                    break
        mpf.close()

if __name__ == '__main__':
    main()
