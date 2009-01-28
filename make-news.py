#!/usr/bin/env python
# vim: set fileencoding=utf8 :
'''\
Usage:

make-news.py [-f format] [article|range]

  Where "type" is one of
    ain : inline article
    apg : article page
    hld : headline linked to article, plus date
    rsi : RSS 2.0 <item/>
    mnu : Main menu li

    article specification is a file name (sans path)
    range specification is a python array range

  Examples
    make-news.py -f hld 0
    make-news.py -f ain 1:3
    make-news.py -f apg 20060607.py
    make-news.py -f hld 20060621b.py
'''

import sys
import getopt
import os
import os.path
import re
from types import *
import time
import datetime
import email.Utils

months = {
    '01': 'Jan', '02': 'Feb', '03': 'Mar', '04': 'Apr',
    '05': 'May', '06': 'Jun', '07': 'Jul', '08': 'Aug',
    '09': 'Sep', '10': 'Oct', '11': 'Nov', '12': 'Dec'
    }

art_re = re.compile(r'([12][90]\d\d)(\d\d)(\d\d)[a-z]?.py')

news_trunc_width = 45

def exit_err(msg=None):
    if msg: print >>sys.stderr, msg
    print >>sys.stderr, __doc__
    sys.exit(1)

def news_dir():
    return os.path.join(os.path.dirname(sys.argv[0]), 'news')

def strip_tags(s):
# Stolen from http://aspn.activestate.com/ASPN/Cookbook/Python/Recipe/440481
# this list is neccesarry because chk() would otherwise not know
# that intag in stripTags() is meant, and not a new intag variable in chk().
    intag = [False]
    stripped = ''

    def chk(c):
        if intag[0]:
            intag[0] = (c != '>')
            return False
        elif c == '<':
            intag[0] = True
            return False
        return True

    for c in s:
        if chk(c): stripped = stripped + c
    return stripped


def print_article(art_file, out_type='ain'):
    m = art_re.match(art_file)
    if not m:
        exit_err('bad article: ' + art_file)

    year = m.group(1)
    month = months[m.group(2)]
    day = int (m.group(3))
    pubtime = time.strptime('%s-%s-%s' % (year, m.group(2), m.group(3)), '%Y-%m-%d')

    parts = {
        'date': '%s %d, %s' % (month, day, year),
        'path': '/news/%s.html' % art_file.split('.')[0],
        'pubDate': email.Utils.formatdate(time.mktime(pubtime))
    }
    execfile(os.path.join(news_dir(), art_file), parts)
    parts['stripped'] = strip_tags(parts['article'])
    if len(parts['headline']) > news_trunc_width:
        parts['headline25'] = parts['headline'][0:news_trunc_width-1]
        parts['headline25'].rstrip()
        parts['headline25'] += '&#x2026;'
    else:
        parts['headline25'] = parts['headline']

    ##### ain
    if out_type == 'ain':
        print '''\
<div class="block">
<h2><a href="%(path)s" class="blue">%(headline)s</a></h2>
<h3 class="medium_grey">%(date)s</h3>
<div class="content">
<p>
%(article)s
</p>
</div>
</div>
'''     % parts
    elif out_type == 'apg':
        print '''\
#include "pageparts.wml"
<wireshark:page-header page-title="%(headline)s">
<wireshark:top-navbar>

<wireshark:left-column>

<wireshark:right-column-start>

<h1>%(headline)s</h1>

<span class="news_date">%(date)s</span>

<p>
%(article)s
</p>

</div>

</div>
  <!-- RIGHT COLUMN ENDS -->

<wireshark:page-footer>\
'''     % parts
    elif out_type == 'hld':
        print '''\
<a href="%(path)s" class="news_headline">%(headline)s</a> &#8212;
<span class="news_date">%(date)s</span><p>
'''     % parts
    elif out_type == 'rsi':
        print '''\
    <item>
      <title>%(headline)s</title>
      <link>http://www.wireshark.org%(path)s</link>
      <pubDate>%(pubDate)s</pubDate>
      <description>
%(stripped)s
      </description>
      <guid>http://www.wireshark.org%(path)s</guid>
    </item>
'''     % parts
    elif out_type == 'mnu':
        print '''\
        news_items.push('<li><a class="black" href="%(path)s">%(headline25)s</a></li>');
'''     % parts

def main():
    if len(sys.argv) < 4:
        exit_err()

    out_type = 'ain'

    try:
        opts, args = getopt.getopt(sys.argv[1:], 'f:')
    except getopt.err, msg:
        exit_err(msg)

    for opt, arg in opts:
        if opt == '-f':
            out_type = arg

    spec = sys.argv[3]

    if art_re.match(spec):
        print_article(spec, out_type)
    else:
        articles = []
        fnames = os.listdir(news_dir())
        for fname in fnames:
            m = art_re.match(fname)
            if m: articles.append(fname)
        articles.sort()
        articles.reverse()

        try:
            art_list = eval('articles[' + spec + ']')
        except IndexError:
            sys.exit(0)
        if type(art_list) is StringType:
            print_article(art_list, out_type)
        else:
            for art in art_list:
                print_article(art, out_type)

if __name__ == '__main__':
    main()
