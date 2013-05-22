#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# $Id: create-filter-directory.py,v 1.3 2005/03/29 22:51:29 gerald Exp $

#
# Imports
#

import glob
import yaml
import sys

py_files = glob.glob('[0-9]*.py')

for pyart in py_files:
    ymlart = pyart.split('.')[0] + '.yml'
    print pyart + ' -> ' + ymlart

    sticky = None
    headline = None
    article = None
    execfile(pyart)
    if sticky is None:
        sys.exit('no sticky')
    if headline is None:
        sys.exit('no headline')
    if article is None:
        sys.exit('no body')

    body = article.strip()
    ymlf = open(ymlart, 'w')
    ymlf.write('''\
---
sticky: %d
headline: "%s"
body: |
    <p>
    %s
    </p>
''' % (sticky, headline.replace('"', r'\"'), body.replace("\n", "\n    ")))

    ymlf.close()

    ymlf = open(ymlart, 'r')
    yaml.load(ymlf)
