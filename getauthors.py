#!/usr/bin/env python
#
# genauthors.py
#
# Given the path to the AUTHORS file in the Ethereal distribution, 
# generate a list of authors suitable for inclusion in introduction.html.
#
# We should probably generate a table at some point instead of using
# preformatted text.
#
# $Id: genauthors.py,v 1.1 2004/02/08 20:08:55 gerald Exp $

import sys
import re
import urllib

maxlen = 0
svn_url = 'http://anonsvn.wireshark.org/wireshark/'

def try_url(url):
    authors = []	# Too bad dictionaries don't preserve sequence order
    global maxlen
    pat = '(.+)\s+<(.+\[AT].+)>'
    authfile = urllib.urlopen(url)
    for line in authfile.readlines():
       m = re.match(pat, line)
       if m != None:
           if len(m.group(1)) > maxlen: maxlen = len(m.group(1))
           authors.append(m.group(1))
           authors.append(m.group(2))
    authfile.close()
    return authors


authors = try_url(svn_url + 'releases/wireshark-' + sys.argv[1] + '/AUTHORS')

if len(authors) < 300:
    authors = try_url(svn_url + 'trunk-' + sys.argv[1] + '/AUTHORS')

if len(authors) < 300:
    print >>sys.stderr, '''\

Usage: %s <version>

Where <version> is a valid wireshark version under 
%s
    ''' % (sys.argv[0], svn_url)
    sys.exit(1)

authors.reverse()
maxlen = maxlen
fmt_str = '    %%-%ds    &lt;%%s&gt;' % (maxlen)

print '''
    Original Author
    -------- ------'''

name = authors.pop()
addr = authors.pop()
print fmt_str % (name, addr)

print '''
    Contributors
    ------------'''


while len(authors) > 1:
    name = authors.pop()
    name = name.strip()
    addr = authors.pop()
    print fmt_str % (name, addr)

