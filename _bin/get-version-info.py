#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''\
get-version-info - Generate Jinja2 macros for version numbers, dates, and sizes.
'''

#
# Imports
#

import urllib2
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
    'stable':      '1.12.8',
    'oldstable':   '1.10.14',
    'development': '2.0.0rc1',
    'generator':   os.path.basename(__file__)
}

#
# Functions
#

# XXX Mynt uses GMT-based date functions. We might want to add a local-fudged time value.
def main():
    version_path = os.path.join(os.path.dirname(__file__), '..', '_templates')
    try:
        req = urllib2.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['stable'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib2.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_win32inst_bytes'] = int(headers['content-length'])
        version_info['stable_win32inst_kilobytes'] = float(version_info['stable_win32inst_bytes']) / 1024
        version_info['stable_win32inst_megabytes'] = float(version_info['stable_win32inst_bytes']) / 1024 / 1024
        version_info['stable_win32inst_rfc2822date'] = headers['last-modified']
        stable_win32inst_time = parsedate_tz(headers['last-modified'])
        print('Got date ' + str(stable_win32inst_time) + ' for ' + version_info['stable'])
        version_info['stable_win32inst_ts'] = mktime_tz(stable_win32inst_time)

        req = urllib2.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['oldstable'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib2.urlopen(req)
        headers = dict(resp.info())
        version_info['oldstable_win32inst_bytes'] = int(headers['content-length'])
        version_info['oldstable_win32inst_rfc2822date'] = headers['last-modified']
        oldstable_win32inst_time = parsedate_tz(headers['last-modified'])
        print('Got date ' + str(oldstable_win32inst_time) + ' for ' + version_info['oldstable'])
        version_info['oldstable_win32inst_ts'] = mktime_tz(oldstable_win32inst_time)

        req = urllib2.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['development'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib2.urlopen(req)
        headers = dict(resp.info())
        version_info['development_win32inst_bytes'] = int(headers['content-length'])
        version_info['development_win32inst_rfc2822date'] = headers['last-modified']
        development_win32inst_time = parsedate_tz(headers['last-modified'])
        print('Got date ' + str(development_win32inst_time) + ' for ' + version_info['development'])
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


{# Deprecated #}
{%% macro download_box() %%}
  <div id="dl_box">

<script type="text/javascript">
document.write("<p><span class=\\"loading\\">Loading…</span></p>");
</script>
<ul>

  <li>Stable Release ({{ stable }})
  <table class="table-ws-download">
    <tbody>
    <tr>
      <td class="dl_arrow" id="win32"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/win32/Wireshark-win32-{{ stable }}.exe">Windows Installer (32-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow" id="win64"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/win64/Wireshark-win64-{{ stable }}.exe">Windows Installer (64-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>

      <td><a class="dl_link" href="{{ download_prefix }}/download/win32/WiresharkPortable-{{ stable }}.paf.exe">Windows PortableApps</a></td>
    </tr>

    <tr>
      <td class="dl_arrow" id="macintel64"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/osx/Wireshark {{ stable }} Intel 64.dmg">OS X 10.6 and later Intel 64-bit .dmg</a> <span class="label label-info">OS X users should try the development release below first</span></td>
    </tr>
    <tr>
      <td class="dl_arrow" id="macintel"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/osx/Wireshark {{ stable }} Intel 32.dmg">OS X 10.6 and later Intel 32-bit .dmg</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/src/wireshark-{{ stable }}.tar.bz2">Source Code</a></td>
    </tr>

  </tbody></table>
  </li>

  {#
  <li>Old Stable Release ({{ oldstable }})
  <table class="table-ws-download>
    <tbody>
    <tr>
      <td class="dl_arrow" id="win32"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/win32/wireshark-win32-{{ oldstable }}.exe">Windows Installer (32-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow" id="win64"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/win64/wireshark-win64-{{ oldstable }}.exe">Windows Installer (64-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/win32/wireshark-{{ oldstable }}.u3p">Windows U3</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>

      <td><a class="dl_link" href="{{ download_prefix }}/download/win32/WiresharkPortable-{{ oldstable }}.paf.exe">Windows PortableApps</a></td>
    </tr>

    <tr>
      <td class="dl_arrow" id="macintel64"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/osx/Wireshark {{ oldstable }} Intel 64.dmg">OS X 10.6 and later Intel 64-bit .dmg</a> <span class="label label-info">OS X users might want to try the development release below</span></td>
    </tr>
    <tr>
      <td class="dl_arrow" id="macintel"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/osx/Wireshark {{ oldstable }} Intel 32.dmg">OS X 10.5 and later Intel 32-bit .dmg</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/src/wireshark-{{ oldstable }}.tar.bz2">Source Code</a></td>
    </tr>
  </tbody></table>
  </li>
  #}

  <li>Development Release ({{ development }})
    <table class="table-ws-download>
    <tbody>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/win64/Wireshark-win64-{{ development }}.exe">Windows Installer (64-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/win32/Wireshark-win32-{{ development }}.exe">Windows Installer</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/win32/WiresharkPortable_{{ development }}.paf.exe">Windows PortableApps</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/osx/Wireshark {{ development }} Intel 64.dmg">OS X 10.6 and later Intel 64-bit .dmg</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/osx/Wireshark {{ development }} Intel 32.dmg">OS X 10.5 and later Intel 32-bit .dmg</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="{{ download_prefix }}/download/src/wireshark-{{ development }}.tar.bz2">Source Code</a></td>
    </tr>
  </tbody></table>
  </li>

  <li>Documentation
  <table>
    <tbody><tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/docs/wsug_html_chunked/">Online (Multiple Pages)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>

      <td><a class="dl_link" href="/docs/wsug_html/">Online (Single Page)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/docs/user-guide-us.pdf">U.S. PDF</a></td>
    </tr>
    <tr>

      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/docs/user-guide-a4.pdf">A4 PDF</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/docs/user-guide.chm">Windows HTML Help</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/docs/">All Documentation</a></td>
    </tr>
  </tbody></table>
  </li>
</ul>
</div>
{%% endmacro %%} ## download_box

''' % version_info

    version_info_f = open(os.path.join(version_path, 'versions.html'), 'w')
    version_info_f.write(content.encode('utf-8'))
    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
