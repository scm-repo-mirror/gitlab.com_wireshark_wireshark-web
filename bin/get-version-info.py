#!/usr/bin/env python3
'''\
get-version-info - Generate Jinja2 macros for version numbers, dates, and sizes.
'''

#
# Imports
#

import os.path
import sys
import time
import traceback
import urllib.request, urllib.error, urllib.parse
from email.utils import parsedate_tz, mktime_tz

#
# Global variables
#

url_pfx = 'https://www.wireshark.org/download/'
version_info = {
    'stable':      '3.4.8',
    'oldstable':   '3.2.16',
    'development': '3.5.0',
    'generator':   os.path.basename(__file__)
}

#
# Functions
#

# XXX Mynt uses GMT-based date functions. We might want to add a local-fudged time value.
def main():
    version_path = os.path.join(os.path.dirname(__file__), '..', 'site', '_templates')
    try:
        req = urllib.request.Request(url_pfx + 'win64/Wireshark-win64-' + version_info['stable'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_win64intel_bytes'] = int(headers['Content-Length'])
        version_info['stable_win64intel_kilobytes'] = float(version_info['stable_win64intel_bytes']) / 1024
        version_info['stable_win64intel_megabytes'] = float(version_info['stable_win64intel_bytes']) / 1024 / 1024
        version_info['stable_win64intel_rfc2822date'] = headers['Last-Modified']
        stable_win64intel_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(stable_win64intel_time) + ' for ' + version_info['stable']))
        version_info['stable_win64intel_ts'] = mktime_tz(stable_win64intel_time)

        req = urllib.request.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['stable'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_win32intel_bytes'] = int(headers['Content-Length'])
        version_info['stable_win32intel_kilobytes'] = float(version_info['stable_win32intel_bytes']) / 1024
        version_info['stable_win32intel_megabytes'] = float(version_info['stable_win32intel_bytes']) / 1024 / 1024
        version_info['stable_win32intel_rfc2822date'] = headers['Last-Modified']
        stable_win32intel_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(stable_win32intel_time) + ' for ' + version_info['stable']))
        version_info['stable_win32intel_ts'] = mktime_tz(stable_win32intel_time)

        req = urllib.request.Request(url_pfx + 'osx/Wireshark%20' + version_info['stable'] + '%20Intel%2064.dmg')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_macos64intel_bytes'] = int(headers['Content-Length'])
        version_info['stable_macos64intel_kilobytes'] = float(version_info['stable_macos64intel_bytes']) / 1024
        version_info['stable_macos64intel_megabytes'] = float(version_info['stable_macos64intel_bytes']) / 1024 / 1024
        version_info['stable_macos64intel_rfc2822date'] = headers['Last-Modified']
        stable_macos64intel_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(stable_macos64intel_time) + ' for ' + version_info['stable']))
        version_info['stable_macos64intel_ts'] = mktime_tz(stable_macos64intel_time)

        req_url = url_pfx + 'win64/Wireshark-win64-' + version_info['oldstable'] + '.exe'
        req = urllib.request.Request(req_url)
        req.get_method = lambda : 'HEAD'
        try:
            resp = urllib.request.urlopen(req)
        except urllib.error.HTTPError:
            print("Unable to open", req_url)
            raise
        headers = dict(resp.info())
        version_info['oldstable_win64intel_bytes'] = int(headers['Content-Length'])
        version_info['oldstable_win64intel_rfc2822date'] = headers['Last-Modified']
        oldstable_win64intel_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(oldstable_win64intel_time) + ' for ' + version_info['oldstable']))
        version_info['oldstable_win64intel_ts'] = mktime_tz(oldstable_win64intel_time)

        try:
            req = urllib.request.Request(url_pfx + 'win64/Wireshark-win64-' + version_info['development'] + '.exe')
            req.get_method = lambda : 'HEAD'
            resp = urllib.request.urlopen(req)
            headers = dict(resp.info())
            version_info['development_win64intel_bytes'] = int(headers['Content-Length'])
            version_info['development_win64intel_rfc2822date'] = headers['Last-Modified']
            development_win64intel_time = parsedate_tz(headers['Last-Modified'])
            print(('Got date ' + str(development_win64intel_time) + ' for ' + version_info['development']))
            version_info['development_win64intel_ts'] = mktime_tz(development_win64intel_time)
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for ' + repr(version_info['development']) + ' ='))
            version_info['development_win64intel_bytes'] = 0
            version_info['development_win64intel_rfc2822date'] = 'unknown'
            version_info['development_win64intel_ts'] = 0

        try:
            req = urllib.request.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['development'] + '.exe')
            req.get_method = lambda : 'HEAD'
            resp = urllib.request.urlopen(req)
            headers = dict(resp.info())
            version_info['development_win32intel_bytes'] = int(headers['Content-Length'])
            version_info['development_win32intel_rfc2822date'] = headers['Last-Modified']
            development_win32intel_time = parsedate_tz(headers['Last-Modified'])
            print(('Got date ' + str(development_win32intel_time) + ' for ' + version_info['development']))
            version_info['development_win32intel_ts'] = mktime_tz(development_win32intel_time)
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for ' + repr(version_info['development']) + ' ='))
            version_info['development_win32intel_bytes'] = 0
            version_info['development_win32intel_rfc2822date'] = 'unknown'
            version_info['development_win32intel_ts'] = 0

        req = urllib.request.Request(url_pfx + 'osx/Wireshark%20' + version_info['stable'] + '%20Intel%2064.dmg')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_macos64intel_bytes'] = int(headers['Content-Length'])
        version_info['stable_macos64intel_kilobytes'] = float(version_info['stable_macos64intel_bytes']) / 1024
        version_info['stable_macos64intel_megabytes'] = float(version_info['stable_macos64intel_bytes']) / 1024 / 1024
        version_info['stable_macos64intel_rfc2822date'] = headers['Last-Modified']
        stable_macos64intel_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(stable_macos64intel_time) + ' for ' + version_info['stable']))
        version_info['stable_macos64intel_ts'] = mktime_tz(stable_macos64intel_time)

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

{%% set stable_win64intel_bytes = '%(stable_win64intel_bytes)d' %%}
{%% set stable_win64intel_kilobytes = '%(stable_win64intel_kilobytes).1f' %%}
{%% set stable_win64intel_megabytes = '%(stable_win64intel_megabytes).1f' %%}

{%% set stable_win32intel_bytes = '%(stable_win32intel_bytes)d' %%}
{%% set stable_win32intel_kilobytes = '%(stable_win32intel_kilobytes).1f' %%}
{%% set stable_win32intel_megabytes = '%(stable_win32intel_megabytes).1f' %%}

{%% set stable_macos64intel_bytes = '%(stable_macos64intel_bytes)d' %%}
{%% set stable_macos64intel_kilobytes = '%(stable_macos64intel_kilobytes).1f' %%}
{%% set stable_macos64intel_megabytes = '%(stable_macos64intel_megabytes).1f' %%}

{%% set stable_win64intel_date = %(stable_win64intel_ts).1f %%} ## %(stable_win64intel_rfc2822date)s
{%% set stable_win32intel_date = %(stable_win32intel_ts).1f %%} ## %(stable_win32intel_rfc2822date)s
{%% set stable_macos64intel_date = %(stable_macos64intel_ts).1f %%} ## %(stable_macos64intel_rfc2822date)s

{%% set oldstable_win64intel_date = %(oldstable_win64intel_ts).1f %%} ## %(oldstable_win64intel_rfc2822date)s

{%% set development_win64intel_date = %(development_win64intel_ts).1f %%} ## %(development_win64intel_rfc2822date)s
{%% set development_win64intel_bytes = '%(development_win64intel_bytes)d' %%}
{%% set development_win32intel_date = %(development_win32intel_ts).1f %%} ## %(development_win32intel_rfc2822date)s
{%% set development_win32intel_bytes = '%(development_win32intel_bytes)d' %%}

{#
  The default prefix for each of the downloads below. fill_dl.js
  will replace this with the nearest mirror.
#}
{%% set download_prefix='https://1.na.dl.wireshark.org' %%}
''' % version_info

    version_info_f = open(os.path.join(version_path, 'versions.html'), 'w')
    version_info_f.write(content)
    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
