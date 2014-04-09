#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# get-authors.py
#
# Given the path to the AUTHORS file in the Wireshark distribution,
# generate a list of authors suitable for inclusion in about.html.
#
# $Id$

#
# Imports
#

import os.path
import sys
import re
import urllib

#
# Global variables
#

# svn_url = 'http://anonsvn.wireshark.org/wireshark/'
# version = 'trunk'

# https://code.wireshark.org/review/gitweb?p=wireshark.git;a=blob_plain;f=AUTHORS;hb=HEAD
# https://code.wireshark.org/review/gitweb?p=wireshark.git;a=blob_plain;f=AUTHORS;hb=refs/heads/master
# https://code.wireshark.org/review/gitweb?p=wireshark.git;a=blob_plain;f=AUTHORS;hb=refs/heads/master-1.10
git_url_pfx = 'https://code.wireshark.org/review/gitweb?p=wireshark.git;a=blob_plain;f=AUTHORS;hb=refs/heads/'
version = 'master'
authors_path = os.path.join(os.path.dirname(__file__), '..', '_templates')

#
# Functions
#

def try_url(url):
    authors = []	# Too bad dictionaries don't preserve sequence order
    pat = '(.+)\s+<(.+\[AT].+)>'
    authfile = urllib.urlopen(url)
    for line in authfile.readlines():
       m = re.match(pat, line, flags=re.IGNORECASE)
       if m != None:
           authors.append(m.group(1))
           authors.append(m.group(2))
    authfile.close()
    return authors

#
# On with the show
#

if len(sys.argv) < 1:
    version = sys.argv[1]

if version.startswith('master'):
    authors = try_url(git_url_pfx + version)
#else:
#    authors = try_url(svn_url + 'releases/wireshark-' + sys.argv[1] + '/AUTHORS')

if len(authors) < 300:
    authors = try_url(git_url_pfx + 'master-' + sys.argv[1])

if len(authors) < 300:
    print >>sys.stderr, '''\

Usage: %s <version>

Where <version> is 'trunk' or a valid wireshark version under
%s
    ''' % (sys.argv[0], git_url_pfx)
    sys.exit(1)

authors.reverse()
fmt_str = '    <tr><td>%s</td><td>&lt;%s&gt;</td></tr>\n'

authors_f = open(os.path.join(authors_path, 'authors.html'), 'w')
authors_f.write('''\
{#
    Author list
    = DO NOT EDIT =
    Automatically generated using %(generator)s
    $Id$
#}
{%% block authors %%}

<tr><th colspan="2">Original Author</th></tr>
''' % { 'generator' : os.path.basename(__file__) } )

name = authors.pop()
addr = authors.pop()
authors_f.write(fmt_str % (name, addr))

authors_f.write(''' \
<tr><th colspan="2">Contributors</th></tr>
''')


while len(authors) > 1:
    name = authors.pop()
    name = name.strip()
    if name == '':
        name = '<i>Name unknown</i>'
    addr = authors.pop()
    authors_f.write(fmt_str % (name, addr))

authors_f.write('''

{% endblock %} {# authors #}
''')
