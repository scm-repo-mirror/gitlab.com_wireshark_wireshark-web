#!/usr/bin/env python3
'''\
get-version-info - Generate Jinja2 macros for version numbers, dates, and sizes.
'''

#
# Imports
#

import json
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
    'stable':           '4.0.2',
    'oldstable':        '3.6.10',
    'development':      None,
    #'development':      '4.0.0rc2',
    'stable_log':       '0.0.0',
    'oldstable_log':    '0.0.0',
    'development_log':  '0.0.0',
    'generator':   os.path.basename(__file__),
    # The default prefix for each of the downloads below. fill_dl.js
    # will replace this with the nearest mirror.
    'download_prefix':  'https://1.na.dl.wireshark.org',
}

#
# Functions
#

# XXX Mynt uses GMT-based date functions. We might want to add a local-fudged time value.
def main():
    try:
        req = urllib.request.Request(url_pfx + 'win64/Wireshark-win64-' + version_info['stable'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_winintel64_bytes'] = int(headers['Content-Length'])
        version_info['stable_winintel64_kilobytes'] = float(version_info['stable_winintel64_bytes']) / 1024
        version_info['stable_winintel64_megabytes'] = float(version_info['stable_winintel64_bytes']) / 1024 / 1024
        version_info['stable_winintel64_rfc2822date'] = headers['Last-Modified']
        stable_winintel64_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(stable_winintel64_time) + ' for ' + version_info['stable']))
        version_info['stable_winintel64_ts'] = mktime_tz(stable_winintel64_time)

        try:
            req = urllib.request.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['stable'] + '.exe')
            req.get_method = lambda : 'HEAD'
            resp = urllib.request.urlopen(req)
            headers = dict(resp.info())
            version_info['stable_winintel32_bytes'] = int(headers['Content-Length'])
            version_info['stable_winintel32_kilobytes'] = float(version_info['stable_winintel32_bytes']) / 1024
            version_info['stable_winintel32_megabytes'] = float(version_info['stable_winintel32_bytes']) / 1024 / 1024
            version_info['stable_winintel32_rfc2822date'] = headers['Last-Modified']
            stable_winintel32_time = parsedate_tz(headers['Last-Modified'])
            print(('Got date ' + str(stable_winintel32_time) + ' for ' + version_info['stable']))
            version_info['stable_winintel32_ts'] = mktime_tz(stable_winintel32_time)
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for Win32 stable (' + repr(version_info['stable']) + ') ='))
            version_info['stable_winintel32_bytes'] = 0
            version_info['stable_winintel32_kilobytes'] = 0
            version_info['stable_winintel32_megabytes'] = 0
            version_info['stable_winintel32_rfc2822date'] = 'unknown'
            version_info['stable_winintel32_ts'] = 0

        req = urllib.request.Request(url_pfx + 'osx/Wireshark%20' + version_info['stable'] + '%20Intel%2064.dmg')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_macosintel64_bytes'] = int(headers['Content-Length'])
        version_info['stable_macosintel64_kilobytes'] = float(version_info['stable_macosintel64_bytes']) / 1024
        version_info['stable_macosintel64_megabytes'] = float(version_info['stable_macosintel64_bytes']) / 1024 / 1024
        version_info['stable_macosintel64_rfc2822date'] = headers['Last-Modified']
        stable_macosintel64_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(stable_macosintel64_time) + ' for ' + version_info['stable']))
        version_info['stable_macosintel64_ts'] = mktime_tz(stable_macosintel64_time)

        req = urllib.request.Request(url_pfx + 'osx/Wireshark%20' + version_info['stable'] + '%20Arm%2064.dmg')
        req.get_method = lambda : 'HEAD'
        resp = urllib.request.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_macosarm64_bytes'] = int(headers['Content-Length'])
        version_info['stable_macosarm64_kilobytes'] = float(version_info['stable_macosarm64_bytes']) / 1024
        version_info['stable_macosarm64_megabytes'] = float(version_info['stable_macosarm64_bytes']) / 1024 / 1024
        version_info['stable_macosarm64_rfc2822date'] = headers['Last-Modified']
        stable_macosarm64_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(stable_macosarm64_time) + ' for ' + version_info['stable']))
        version_info['stable_macosarm64_ts'] = mktime_tz(stable_macosintel64_time)

        req_url = url_pfx + 'win64/Wireshark-win64-' + version_info['oldstable'] + '.exe'
        req = urllib.request.Request(req_url)
        req.get_method = lambda : 'HEAD'
        try:
            resp = urllib.request.urlopen(req)
        except urllib.error.HTTPError:
            print("Unable to open", req_url)
            raise
        headers = dict(resp.info())
        version_info['oldstable_winintel64_bytes'] = int(headers['Content-Length'])
        version_info['oldstable_winintel64_rfc2822date'] = headers['Last-Modified']
        oldstable_winintel64_time = parsedate_tz(headers['Last-Modified'])
        print(('Got date ' + str(oldstable_winintel64_time) + ' for ' + version_info['oldstable']))
        version_info['oldstable_winintel64_ts'] = mktime_tz(oldstable_winintel64_time)

        try:
            req = urllib.request.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['oldstable'] + '.exe')
            req.get_method = lambda : 'HEAD'
            resp = urllib.request.urlopen(req)
            headers = dict(resp.info())
            version_info['oldstable_winintel32_bytes'] = int(headers['Content-Length'])
            version_info['oldstable_winintel32_rfc2822date'] = headers['Last-Modified']
            oldstable_winintel32_time = parsedate_tz(headers['Last-Modified'])
            print(('Got date ' + str(oldstable_winintel32_time) + ' for ' + version_info['oldstable']))
            version_info['oldstable_winintel32_ts'] = mktime_tz(oldstable_winintel32_time)
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for Win32 oldstable (' + repr(version_info['oldstable']) + ') ='))
            version_info['oldstable_winintel32_bytes'] = 0
            version_info['oldstable_winintel32_rfc2822date'] = 'unknown'
            version_info['oldstable_winintel32_ts'] = 0

        try:
            req = urllib.request.Request(url_pfx + 'win64/Wireshark-win64-' + version_info['development'] + '.exe')
            req.get_method = lambda : 'HEAD'
            resp = urllib.request.urlopen(req)
            headers = dict(resp.info())
            version_info['development_winintel64_bytes'] = int(headers['Content-Length'])
            version_info['development_winintel64_rfc2822date'] = headers['Last-Modified']
            development_winintel64_time = parsedate_tz(headers['Last-Modified'])
            print(('Got date ' + str(development_winintel64_time) + ' for ' + version_info['development']))
            version_info['development_winintel64_ts'] = mktime_tz(development_winintel64_time)
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for Win64 development (' + repr(version_info['development']) + ') ='))
            version_info['development_winintel64_bytes'] = 0
            version_info['development_winintel64_rfc2822date'] = 'unknown'
            version_info['development_winintel64_ts'] = 0

        try:
            req = urllib.request.Request(url_pfx + 'osx/Wireshark%20' + version_info['development'] + '%20Intel%2064.dmg')
            req.get_method = lambda : 'HEAD'
            resp = urllib.request.urlopen(req)
            headers = dict(resp.info())
            version_info['development_macosintel64_bytes'] = int(headers['Content-Length'])
            version_info['development_macosintel64_kilobytes'] = float(version_info['development_macosintel64_bytes']) / 1024
            version_info['development_macosintel64_megabytes'] = float(version_info['development_macosintel64_bytes']) / 1024 / 1024
            version_info['development_macosintel64_rfc2822date'] = headers['Last-Modified']
            development_macosintel64_time = parsedate_tz(headers['Last-Modified'])
            print(('Got date ' + str(development_macosintel64_time) + ' for ' + version_info['development']))
            version_info['development_macosintel64_ts'] = mktime_tz(development_macosintel64_time)
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for macOS Intel development (' + repr(version_info['development']) + ') ='))
            version_info['development_macosintel64_bytes'] = 0
            version_info['development_macosintel64_rfc2822date'] = 'unknown'
            version_info['development_macosintel64_ts'] = 0

        try:
            req = urllib.request.Request(url_pfx + 'osx/Wireshark%20' + version_info['development'] + '%20Arm%2064.dmg')
            req.get_method = lambda : 'HEAD'
            resp = urllib.request.urlopen(req)
            headers = dict(resp.info())
            version_info['development_macosarm64_bytes'] = int(headers['Content-Length'])
            version_info['development_macosarm64_kilobytes'] = float(version_info['development_macosarm64_bytes']) / 1024
            version_info['development_macosarm64_megabytes'] = float(version_info['development_macosarm64_bytes']) / 1024 / 1024
            version_info['development_macosarm64_rfc2822date'] = headers['Last-Modified']
            development_macosarm64_time = parsedate_tz(headers['Last-Modified'])
            print(('Got date ' + str(development_macosarm64_time) + ' for ' + version_info['development']))
            version_info['development_macosarm64_ts'] = mktime_tz(development_macosarm64_time)
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for macOS Arm development (' + repr(version_info['development']) + ') ='))
            version_info['development_macosarm64_bytes'] = 0
            version_info['development_macosarm64_rfc2822date'] = 'unknown'
            version_info['development_macosarm64_ts'] = 0

        # XXX Logray placeholders
        fake_date = 'Sat, 01 Jan 2022 00:00:00 GMT'
        fake_time = parsedate_tz(fake_date)
        version_info['stable_log_winintel64_rfc2822date'] = fake_date
        version_info['stable_log_winintel64_ts'] = mktime_tz(fake_time)
        version_info['stable_log_macosintel64_rfc2822date'] = fake_date
        version_info['stable_log_macosintel64_ts'] = mktime_tz(fake_time)
        version_info['stable_log_macosarm64_rfc2822date'] = fake_date
        version_info['stable_log_macosarm64_ts'] = mktime_tz(fake_time)
        version_info['oldstable_log_winintel64_rfc2822date'] = fake_date
        version_info['oldstable_log_winintel64_ts'] = mktime_tz(fake_time)
        version_info['development_log_winintel64_rfc2822date'] = fake_date
        version_info['development_log_winintel64_ts'] = mktime_tz(fake_time)
        version_info['development_log_winintel64_bytes'] = 0
        version_info['development_log_macosintel64_rfc2822date'] = fake_date
        version_info['development_log_macosintel64_ts'] = mktime_tz(fake_time)
        version_info['development_log_macosarm64_rfc2822date'] = fake_date
        version_info['development_log_macosarm64_ts'] = mktime_tz(fake_time)


    except:
        traceback.print_exc()
        return 1

    version_path = os.path.join(os.path.dirname(__file__), '..', 'src', 'components', 'Download', 'Versions.json')
    with open (version_path, 'w') as vj:
        json.dump(version_info, vj, sort_keys=True, indent=4)

    content = u'''\
{#
    Version definitions and macros
    = Do not edit =
    Automatically generated using %(generator)s
#}

{%% set stable = '%(stable)s' %%}
{%% set oldstable = '%(oldstable)s' %%}
{%% set development = '%(development)s' %%}

{%% set stable_winintel64_bytes = '%(stable_winintel64_bytes)d' %%}
{%% set stable_winintel64_kilobytes = '%(stable_winintel64_kilobytes).1f' %%}
{%% set stable_winintel64_megabytes = '%(stable_winintel64_megabytes).1f' %%}

{%% set stable_macosintel64_bytes = '%(stable_macosintel64_bytes)d' %%}
{%% set stable_macosintel64_kilobytes = '%(stable_macosintel64_kilobytes).1f' %%}
{%% set stable_macosintel64_megabytes = '%(stable_macosintel64_megabytes).1f' %%}

{%% set stable_macosarm64_bytes = '%(stable_macosarm64_bytes)d' %%}
{%% set stable_macosarm64_kilobytes = '%(stable_macosarm64_kilobytes).1f' %%}
{%% set stable_macosarm64_megabytes = '%(stable_macosarm64_megabytes).1f' %%}

{%% set stable_winintel64_date = %(stable_winintel64_ts).1f %%} ## %(stable_winintel64_rfc2822date)s
{%% set stable_macosintel64_date = %(stable_macosintel64_ts).1f %%} ## %(stable_macosintel64_rfc2822date)s
{%% set stable_macosarm64_date = %(stable_macosarm64_ts).1f %%} ## %(stable_macosarm64_rfc2822date)s

{%% set oldstable_winintel64_date = %(oldstable_winintel64_ts).1f %%} ## %(oldstable_winintel64_rfc2822date)s

{%% set oldstable_winintel32_bytes = '%(oldstable_winintel32_bytes)d' %%}
{%% set oldstable_winintel32_date = %(oldstable_winintel32_ts).1f %%} ## %(oldstable_winintel32_rfc2822date)s

{%% set development_winintel64_date = %(development_winintel64_ts).1f %%} ## %(development_winintel64_rfc2822date)s
{%% set development_winintel64_bytes = '%(development_winintel64_bytes)d' %%}

{%% set development_macosintel64_date = %(development_macosintel64_ts).1f %%} ## %(development_macosintel64_rfc2822date)s
{%% set development_macosintel64_bytes = '%(development_macosintel64_bytes)d' %%}

{%% set development_macosarm64_date = %(development_macosarm64_ts).1f %%} ## %(development_macosarm64_rfc2822date)s
{%% set development_macosarm64_bytes = '%(development_macosarm64_bytes)d' %%}


{%% set stable_log = '%(stable_log)s' %%}
{%% set oldstable_log = '%(oldstable_log)s' %%}
{%% set development_log = '%(development_log)s' %%}

{%% set stable_log_winintel64_date = %(stable_log_winintel64_ts).1f %%} ## %(stable_log_winintel64_rfc2822date)s
{%% set stable_log_macosintel64_date = %(stable_log_macosintel64_ts).1f %%} ## %(stable_log_macosintel64_rfc2822date)s
{%% set stable_log_macosarm64_date = %(stable_log_macosarm64_ts).1f %%} ## %(stable_log_macosarm64_rfc2822date)s

{%% set oldstable_log_winintel64_date = %(oldstable_log_winintel64_ts).1f %%} ## %(oldstable_log_winintel64_rfc2822date)s

{%% set development_log_winintel64_date = %(development_log_winintel64_ts).1f %%} ## %(development_log_winintel64_rfc2822date)s
{%% set development_log_winintel64_bytes = '%(development_log_winintel64_bytes)d' %%}

{%% set development_log_macosintel64_date = %(development_log_macosintel64_ts).1f %%} ## %(development_log_macosintel64_rfc2822date)s
{%% set development_log_macosarm64_date = %(development_log_macosarm64_ts).1f %%} ## %(development_log_macosarm64_rfc2822date)s

{#
  The default prefix for each of the downloads below. fill_dl.js
  will replace this with the nearest mirror.
#}
{%% set download_prefix='https://1.na.dl.wireshark.org' %%}
''' % version_info

    mynt_version_path = os.path.join(os.path.dirname(__file__), '..', 'site', '_templates')
    version_info_f = open(os.path.join(mynt_version_path, 'versions.html'), 'w')
    version_info_f.write(content)
    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
