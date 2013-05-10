#!/usr/bin/env python
# -*- coding: utf-8 -*-
# vim: set fileencoding=utf8 :
'''\
Usage:

create-news.py [-f format] [article|range]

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

#
# Imports
#

import codecs
import sys
import glob
import os
import os.path
import re
from types import *
import time
import datetime
import yaml
from string import Template

#
# Global variables
#

months = {
    '01': 'Jan', '02': 'Feb', '03': 'Mar', '04': 'Apr',
    '05': 'May', '06': 'Jun', '07': 'Jul', '08': 'Aug',
    '09': 'Sep', '10': 'Oct', '11': 'Nov', '12': 'Dec'
    }

art_re = re.compile(r'([12][90]\d\d)(\d\d)(\d\d)[a-z]?.yml')

news_trunc_width = 45

#
# Functions
#

def exit_err(msg=None):
    if msg: print >>sys.stderr, msg
    print >>sys.stderr, __doc__
    sys.exit(1)


def main():
    news_path = os.path.join(os.path.dirname(__file__), '..', 'news')
    this_path = os.path.join('_bin', os.path.basename(__file__))
    os.chdir(news_path)

    yarticles = glob.glob(os.path.join('_src', '20*.yml'))
    yarticles.sort()
    yarticles.reverse()

    tmpl_f = codecs.open(os.path.join('_src', 'news-article-template.html'), mode='r', encoding='utf-8')
    tmpl_data = tmpl_f.read().encode('ascii', 'xmlcharrefreplace')

    for yart in yarticles:
        res = art_re.search(yart)
        if res:
            year = int(res.group(1))
            month = int(res.group(2))
            day = int(res.group(3))
            yart_f = codecs.open(yart, mode='r', encoding='utf-8')
            yart_data = yart_f.read().encode('ascii', 'xmlcharrefreplace')
            yart_f.close()
            article = yaml.load(yart_data)
            article['timestamp'] = time.mktime(datetime.datetime(year, month, day).timetuple())

            print year, month, day, article['headline']
            hart = os.path.splitext(os.path.basename(yart))[0] + '.html'
            hart_f = open(hart, 'w')
            hart_f.write(Template(tmpl_data).safe_substitute(article))
            hart_f.close()


    #    print_article(spec, out_type)
    #else:
    #    articles = []
    #    fnames = os.listdir(news_dir())
    #    for fname in fnames:
    #        m = art_re.match(fname)
    #        if m: articles.append(fname)
    #    articles.sort()
    #    articles.reverse()
    #
    #    try:
    #        art_list = eval('articles[' + spec + ']')
    #    except IndexError:
    #        sys.exit(0)
    #    if type(art_list) is StringType:
    #        print_article(art_list, out_type)
    #    else:
    #        for art in art_list:
    #            print_article(art, out_type)

#
# On with the show
#
if __name__ == '__main__':
    profile = 0
    if profile:
        profile.run('main()')
    else:
        sys.exit(main())
