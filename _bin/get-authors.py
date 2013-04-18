#!/usr/bin/env python
#
# genauthors.py
#
# Given the path to the AUTHORS file in the Wireshark distribution,
# generate a list of authors suitable for inclusion in about.html.
#
# $Id: genauthors.py,v 1.1 2004/02/08 20:08:55 gerald Exp $

import sys
import re
import urllib

svn_url = 'http://anonsvn.wireshark.org/wireshark/'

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

version = 'trunk'
if len(sys.argv) < 1:
    version = sys.argv[1]

if version.startswith('trunk'):
    authors = try_url(svn_url + 'trunk/AUTHORS')
else:
    authors = try_url(svn_url + 'releases/wireshark-' + sys.argv[1] + '/AUTHORS')

if len(authors) < 300:
    authors = try_url(svn_url + 'trunk-' + sys.argv[1] + '/AUTHORS')

if len(authors) < 300:
    print >>sys.stderr, '''\

Usage: %s <version>

Where <version> is 'trunk' or a valid wireshark version under
%s
    ''' % (sys.argv[0], svn_url)
    sys.exit(1)

authors.reverse()
fmt_str = '    <tr><td>%s</td><td>&lt;%s&gt;</td></tr>'

print ''' \
{%% block authors %%}

<tr><th colspan="2">Original Author</th></tr>
'''

name = authors.pop()
addr = authors.pop()
print fmt_str % (name, addr)

print '''
<tr><th colspan="2">Contributors</th></tr>
'''


while len(authors) > 1:
    name = authors.pop()
    name = name.strip()
    if name == '':
        name = '<i>Name unknown</i>'
    addr = authors.pop()
    print fmt_str % (name, addr)

print '''

{%% endblock %%} {# authors #}
'''
