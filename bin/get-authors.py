#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# get-authors.py
#
# Given the path to the AUTHORS file in the Wireshark distribution,
# generate a list of authors suitable for inclusion in about.html.
#

#
# Imports
#

import os.path
import sys
import re
import urllib.request, urllib.parse, urllib.error

#
# Global variables
#

git_url_tmpl = u'https://gitlab.com/wireshark/wireshark/-/raw/{}/AUTHORS'
version = u'master'
authors_path = os.path.join(os.path.dirname(__file__), '..', 'site', '_templates')

#
# Functions
#

def try_url(url):
    authors = []	# Too bad dictionaries don't preserve sequence order
    pat = '(.+)\s+<(.+\[AT].+)>'
    req_headers = { 'User-Agent': 'Wireshark get-authors' }
    req = urllib.request.Request(url, headers=req_headers)
    authfile = urllib.request.urlopen(req)
    for line in authfile.readlines():
       m = re.match(pat, line.decode('utf-8'), flags=re.IGNORECASE)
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
    authors = try_url(git_url_tmpl.format(version))

if len(authors) < 300:
    authors = try_url(git_url_tmpl.format('master-' + sys.argv[1]))

if len(authors) < 300:
    print('''\

Usage: %s <version>

Where <version> is 'trunk' or a valid wireshark version under
%s
    ''' % (sys.argv[0], git_url_tmpl), file=sys.stderr)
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
