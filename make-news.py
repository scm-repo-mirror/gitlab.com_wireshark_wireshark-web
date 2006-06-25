#!/usr/bin/env python
'''\
Usage:

make-news.py [-t type] [article|range]

  Where "type" is one of
    a : article file name (sans path)
    h : headline

  Examples
    make-news.py -t a 1:3
    make-news.py -t h 20060607
    make-news.py -t h 20060621b
'''

import sys
import getopt
import os
import os.path
import re

months = {
    '01': 'Jan', '02': 'Feb', '03': 'Mar', '04': 'Apr',
    '05': 'May', '06': 'Jun', '07': 'Jul', '08': 'Aug',
    '09': 'Sep', '10': 'Oct', '11': 'Nov', '12': 'Dec'
    }

art_re = re.compile(r'([12][90]\d\d)(\d\d)(\d\d)[a-z]?.py')

def exit_err(msg=None):
    if msg: print >>sys.stderr, msg
    print >>sys.stderr, __doc__
    sys.exit(1)

def print_article(art_file, full=True):
    m = art_re.match(art_file)
    if not m:
        exit_err('bad article: ' + art_file)

    year = m.group(1)
    month = months[m.group(2)]
    day = int (m.group(3))

    parts = {}
    execfile(os.path.join('news', art_file), parts)
    print 'title: ' + parts['title']

def main():
    if len(sys.argv) < 4:
        exit_err()

    full = True

    try:
        opts, args = getopt.getopt(sys.argv[1:], 't:')
    except getopt.err, msg:
        exit_err(msg)

    for opt, arg in opts:
        if opt is '-t':
            if arg is 'h': full = False

    spec = sys.argv[3]

    if art_re.match(spec):
        print_article(spec, full)
    else:
        articles = []
        fnames = os.listdir('news')
        for fname in fnames:
            m = art_re.match(fname)
            if m: articles.append(fname)
        articles.sort()

        art_list = eval('articles[' + spec + ']')
        for art in art_list:
            print_article(art, full)

if __name__ == '__main__':
    main()
