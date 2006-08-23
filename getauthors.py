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

pat = '(.+)\s+<(.+\[AT].+)>'
maxlen = 0
authors = []	# Too bad dictionaries don't preserve sequence order
url_pre = 'http://anonsvn.wireshark.org/wireshark/releases'

try:
    authfile = urllib.urlopen(url_pre + '/wireshark-' + sys.argv[1] + '/AUTHORS')
    for line in authfile.readlines():
       m = re.match(pat, line)
       if m != None:
           if len(m.group(1)) > maxlen: maxlen = len(m.group(1))
           authors.append(m.group(1))
           authors.append(m.group(2))
    authfile.close()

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

except:
    print >>sys.stderr, '''\
Usage: %s <version>

Where <version> is a valid wireshark version under 
%s
    ''' % (sys.argv[0], url_pre)


