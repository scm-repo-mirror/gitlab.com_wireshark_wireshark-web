#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''\
get-version-info - Generate Jinja2 macros for version numbers, dates, and sizes.
'''

#
# Imports
#

import urllib.request, urllib.error, urllib.parse
import os.path
import time
import sys
import traceback
from email.utils import parsedate_tz, mktime_tz

#
# Global variables
#

url_pfx = 'https://www.wireshark.org/download/'
version_info = {
    'stable':      '2.4.3',
    'oldstable':   '2.2.11',
    'development': '2.4.0rc2',
    'generator':   os.path.basename(__file__)
}

#
# Functions
#

# XXX Mynt uses GMT-based date functions. We might want to add a local-fudged time value.
def main():
    version_path = os.path.join(os.path.dirname(__file__), '..', '_templates')
    try:
        req = urllib.request.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['stable'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_win32inst_bytes'] = int(headers['Content-Length'])
        version_info['stable_win32inst_kilobytes'] = float(version_info['stable_win32inst_bytes']) / 1024
        version_info['stable_win32inst_megabytes'] = float(version_info['stable_win32inst_bytes']) / 1024 / 1024
        version_info['stable_win32inst_rfc2822date'] = headers['Last-Modified']
        stable_win32inst_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(stable_win32inst_time) + ' for ' + version_info['stable']))
        version_info['stable_win32inst_ts'] = mktime_tz(stable_win32inst_time)

        req = urllib.request.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['oldstable'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['oldstable_win32inst_bytes'] = int(headers['Content-Length'])
        version_info['oldstable_win32inst_rfc2822date'] = headers['Last-Modified']
        oldstable_win32inst_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(oldstable_win32inst_time) + ' for ' + version_info['oldstable']))
        version_info['oldstable_win32inst_ts'] = mktime_tz(oldstable_win32inst_time)

        req = urllib.request.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['development'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['development_win32inst_bytes'] = int(headers['Content-Length'])
        version_info['development_win32inst_rfc2822date'] = headers['Last-Modified']
        development_win32inst_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(development_win32inst_time) + ' for ' + version_info['development']))
        version_info['development_win32inst_ts'] = mktime_tz(development_win32inst_time)

    except:
        traceback.print_exc()
        return 1

    content = u'''\
{#
    Version definitions and macros
    = Do not edit =
    Automatically generated using %(generator)s
#}

{%% set stable = '%(stable)s' %%}
{%% set oldstable = '%(oldstable)s' %%}
{%% set development = '%(development)s' %%}

{%% set stable_win32inst_bytes = '%(stable_win32inst_bytes)d' %%}
{%% set stable_win32inst_kilobytes = '%(stable_win32inst_kilobytes).1f' %%}
{%% set stable_win32inst_megabytes = '%(stable_win32inst_megabytes).1f' %%}

{%% set stable_win32inst_date = %(stable_win32inst_ts).1f %%} ## %(stable_win32inst_rfc2822date)s
{%% set oldstable_win32inst_date = %(oldstable_win32inst_ts).1f %%} ## %(oldstable_win32inst_rfc2822date)s
{%% set development_win32inst_date = %(development_win32inst_ts).1f %%} ## %(development_win32inst_rfc2822date)s

{#
  The default prefix for each of the downloads below. fill_dl.js
  will replace this with the nearest mirror.
#}
{%% set download_prefix='https://1.na.dl.wireshark.org' %%}

{#


set oldstable-relday whitespace=delete>
<include command="date -d <get-var oldstable_win32inst_date> +%%-d">
</define-tag>;;;wireshark:oldstable-relday

set oldstable-relmonth whitespace=delete>
<include command="date -d <get-var oldstable_win32inst_date> +%%-m">
</define-tag>;;;wireshark:oldstable-relmonth

set oldstable-relyear whitespace=delete>
<substring <get-var oldstable_win32inst_date> 0 4 >
</define-tag>;;;wireshark:oldstable-relyear

set oldstable-relfulldate whitespace=delete>
<include command="date -d <get-var oldstable_win32inst_date> '+%%B %%-d, %%Y'">
</define-tag>;;;wireshark:oldstable-relfulldate

set development-relday whitespace=delete>
<include command="date -d <get-var development_win32inst_date> +%%-d">
</define-tag>;;;wireshark:development-relday

set development-relmonth whitespace=delete>
<include command="date -d <get-var development_win32inst_date> +%%-m">
</define-tag>;;;wireshark:development-relmonth

set development-relyear whitespace=delete>
<substring <get-var development_win32inst_date> 0 4 >
</define-tag>;;;wireshark:development-relyear

set development-relfulldate whitespace=delete>
<include command="date -d <get-var development_win32inst_date> '+%%B %%-d, %%Y'">
</define-tag>;;;wireshark:development-relfulldate

set development-relrfc822date whitespace=delete>
<include command="date -d <get-var development_win32inst_date> '+%%a, %%d %%b %%Y %%T %%z'">
</define-tag>;;;wireshark:development-relrfc822date
#}

''' % version_info

    version_info_f = open(os.path.join(version_path, 'versions.html'), 'w')
    version_info_f.write(content)
    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
