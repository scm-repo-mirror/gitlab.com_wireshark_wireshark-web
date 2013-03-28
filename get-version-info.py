#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''\
get-version-info - Generate Jinja2 macros for version numbers, dates, and sizes.
'''

import urllib2
import os.path
import time
import sys
import traceback
from email.utils import parsedate


url_pfx = 'http://www.wireshark.org/download/'
version_info = {
    'stable':      '1.8.6',
    'oldstable':   '1.6.14',
    'development': '1.9.2',
    'generator':   os.path.basename(__file__)
}

def main():
    try:
        req = urllib2.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['stable'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib2.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_win32inst_bytes'] = headers['content-length']
        stable_win32inst_time = parsedate(headers['last-modified'])
        version_info['stable_win32inst_ts'] = time.mktime(stable_win32inst_time)
        version_info['stable_win32inst_isodate'] = time.strftime('%Y-%m-%d', stable_win32inst_time)

        # XXX - Fix after the 1.8 -> 1.10 transition
        req = urllib2.Request(url_pfx + 'win32/wireshark-win32-' + version_info['oldstable'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib2.urlopen(req)
        headers = dict(resp.info())
        version_info['stable_win32inst_bytes'] = headers['content-length']
        stable_win32inst_time = parsedate(headers['last-modified'])
        version_info['oldstable_win32inst_ts'] = time.mktime(stable_win32inst_time)
        version_info['oldstable_win32inst_isodate'] = time.strftime('%Y-%m-%d', stable_win32inst_time)

        req = urllib2.Request(url_pfx + 'win32/Wireshark-win32-' + version_info['development'] + '.exe')
        req.get_method = lambda : 'HEAD'
        resp = urllib2.urlopen(req)
        headers = dict(resp.info())
        version_info['development_win32inst_bytes'] = headers['content-length']
        stable_win32inst_time = parsedate(headers['last-modified'])
        version_info['development_win32inst_ts'] = time.mktime(stable_win32inst_time)
        version_info['development_win32inst_isodate'] = time.strftime('%Y-%m-%d', stable_win32inst_time)

    except:
        traceback.print_exc()
        return 1

    content = u'''\
{#
    Version definitions and macros
    = DO NOT EDIT =
    Automatically generated using %(generator)s
    $Id$
#}

{%% set stable_win32inst_bytes = %(stable_win32inst_bytes)s %%}
{%% set stable_win32inst_date = %(stable_win32inst_ts).1f %%} ## %(stable_win32inst_isodate)s
{%% set oldstable_win32inst_date = %(oldstable_win32inst_ts).1f %%} ## %(oldstable_win32inst_isodate)s
{%% set development_win32inst_date = %(development_win32inst_ts).1f %%} ## %(development_win32inst_isodate)s

{%% set stable = '%(stable)s' %%}
{%% set oldstable = '%(oldstable)s' %%}
{%% set development = '%(development)s' %%}

{#
set stable-win32inst-b whitespace=delete>
<get-var stable_win32inst_bytes>
</define-tag>;;;wireshark:stable-win32inst-b

set stable-win32inst-kb whitespace=delete>
<divide <get-var stable_win32inst_bytes> 1024.0>
</define-tag>;;;wireshark:stable-win32inst-kb

set stable-win32inst-mb whitespace=delete>
<divide <get-var stable_win32inst_bytes> 1024.0 1024.0>
</define-tag>;;;wireshark:stable-win32inst-mb

set stable-relday whitespace=delete>
<include command="date -d <get-var stable_win32inst_date> +%%d">
</define-tag>;;;wireshark:stable-relday

set stable-relmonth whitespace=delete>
<include command="date -d <get-var stable_win32inst_date> +%%m">
</define-tag>;;;wireshark:stable-relmonth

set stable-relyear whitespace=delete>
<substring <get-var stable_win32inst_date> 0 4 >
</define-tag>;;;wireshark:stable-relyear

set stable-relfulldate whitespace=delete>
<include command="date -d <get-var stable_win32inst_date> '+%%B %%-d, %%Y'">
</define-tag>;;;wireshark:stable-relfulldate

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


{%% macro download_box() %%}
  <div id="dl_box">

<script type="text/javascript">
document.write("<p><span class=\\"loading\\">Loading…</span></p>");
</script>
<ul>

  <li>Stable Release ({{ stable }})
  <table>
    <tbody>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win32/Wireshark-win32-{{ stable }}.exe">Windows Installer (32-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win64/Wireshark-win64-{{ stable }}.exe">Windows Installer (64-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win32/Wireshark-{{ stable }}.u3p">Windows U3</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>

      <td><a class="dl_link" href="/download/win32/WiresharkPortable-{{ stable }}.paf.exe">Windows PortableApps</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/osx/Wireshark {{ stable }} Intel 64.dmg">OS X 10.6 and later Intel 64-bit .dmg</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/osx/Wireshark {{ stable }} Intel 32.dmg">OS X 10.5 and later Intel 32-bit .dmg</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/osx/Wireshark {{ stable }} PPC 32.dmg">OS X 10.5 and later PPC 32-bit .dmg</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/src/wireshark-{{ stable }}.tar.bz2">Source Code</a></td>
    </tr>

  </tbody></table>
  </li>

  <li>Old Stable Release ({{ oldstable }})
  <table>
    <tbody>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win32/wireshark-win32-{{ oldstable }}.exe">Windows Installer (32-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win64/wireshark-win64-{{ oldstable }}.exe">Windows Installer (64-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win32/wireshark-{{ oldstable }}.u3p">Windows U3</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>

      <td><a class="dl_link" href="/download/win32/WiresharkPortable-{{ oldstable }}.paf.exe">Windows PortableApps</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/osx/Wireshark {{ oldstable }} Intel 64.dmg">OS X 10.6 and later Intel 64-bit .dmg</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/osx/Wireshark {{ oldstable }} Intel 32.dmg">OS X 10.5 and later Intel 32-bit .dmg</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/osx/Wireshark {{ oldstable }} PPC 32.dmg">OS X 10.5 and later PPC 32-bit .dmg</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/src/wireshark-{{ oldstable }}.tar.bz2">Source Code</a></td>
    </tr>
  </tbody></table>
  </li>

  <li>Development Release ({{ development }})
    <table>
    <tbody>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win64/Wireshark-win64-{{ development }}.exe">Windows Installer (64-bit)</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win32/Wireshark-win32-{{ development }}.exe">Windows Installer</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win32/Wireshark-{{ development }}.u3p">Windows U3</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/win32/WiresharkPortable-{{ development }}.paf.exe">Windows PortableApps</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/osx/Wireshark {{ development }} Intel 64.dmg">OS X 10.6 and later Intel 64-bit .dmg</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/osx/Wireshark {{ development }} Intel 32.dmg">OS X 10.5 and later Intel 32-bit .dmg</a></td>
    </tr>
    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/osx/Wireshark {{ development }} PPC 32.dmg">OS X 10.5 and later PPC 32-bit .dmg</a></td>
    </tr>

    <tr>
      <td class="dl_arrow"> </td>
      <td><a class="dl_link" href="/download/src/wireshark-{{ development }}.tar.bz2">Source Code</a></td>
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

    sys.stdout.write(content.encode('utf-8'))
    return 0

if __name__ == "__main__":
    sys.exit(main())
