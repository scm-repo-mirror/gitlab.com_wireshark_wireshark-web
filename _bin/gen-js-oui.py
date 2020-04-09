#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''\
gen-js-oui - Generates a list of OUIs formatted as a JavaScript array.
'''
# $Id$

#
# Imports
#

import os.path
import re
import sys
import urllib.request, urllib.parse, urllib.error

import jsmin

manuf_url = 'https://code.wireshark.org/review/gitweb?p=wireshark.git;a=blob_plain;f=manuf'
manuf_js = os.path.join(os.path.dirname(__file__), '..', '_assets', 'js', 'manuf.js')

re_l = []
# xx:xx:xx    shortdesc
re_l.append( re.compile('([0-9a-f][0-9a-f]:[0-9a-f:]+)\s([^#]+$)', re.I) )
# xx:xx:xx    shortdesc # longdesc
re_l.append( re.compile('([0-9a-f][0-9a-f]:[0-9a-f:]+)[^#]+\#\s+(.*)', re.I) )
# xx-xx-xx    longdesc
re_l.append( re.compile('([0-9a-f][0-9a-f]-[0-9a-f-]+)\s+(.*)', re.I) )
# xx-xx-xx/xx longdesc
re_l.append( re.compile('([0-9a-f][0-9a-f]-[0-9a-f-]+)/(\d+)\s+(.*)', re.I) )

pfx_trans = str.maketrans('', '', ':-')
desc_trans = str.maketrans('', '', '"')

def main():
    min_entries = 1000
    entry_count = 0
    content = 'var oui = new Array('

    try:
        print('Fetching manuf.')
        req_headers = { 'User-Agent': 'Wireshark make-manuf' }
        req = urllib.request.Request(manuf_url, headers=req_headers)
        mf = urllib.request.urlopen(req)
        comma = ''
        for line in mf:
            entry = {'comma': comma}
            line = line.strip()
            line = line.decode('utf-8')
            for m_re in re_l:
                m = m_re.match(line)
                if m:
                    entry['pfx']  = m.group(1)
                    entry['pfx'] = entry['pfx'].lower()
                    entry['pfx'] = entry['pfx'].translate(pfx_trans)
                    if m.lastindex == 3:
                        entry['mask'] = int(m.group(2))
                        entry['desc'] = m.group(3)
                    elif m.lastindex == 2:
                        entry['mask'] = len(entry['pfx']) * 4
                        entry['desc'] = m.group(2)
            if len(entry) == 4:
                entry['desc'] = entry['desc'].translate(desc_trans)
                content += '''%(comma)s
{
    "pfx": "%(pfx)s",
    "mask": %(mask)d,
    "desc": "%(desc)s"
}''' % entry
                entry_count += 1
#            else:
#                print '%s\n// %s' % (comma, line)
                comma = ','
    except IOError as err:
        print('Oops: {}'.format(err.getcode()))
        return 1

    if entry_count < min_entries:
        print(('Too few entries: %d' % entry_count))
        return 1

    content += '\n);'
    print(('%d entries. Minifying.' % entry_count))
    mincontent = jsmin.jsmin(content)

    try:
        fh = open(manuf_js, 'w')
        fh.write(mincontent)
        fh.close()
    except:
        print(("Can't write " + manuf_js))
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())
