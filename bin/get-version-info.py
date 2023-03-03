#!/usr/bin/env python3
'''\
get-version-info - Generate Jinja2 macros for version numbers, dates, and sizes.
'''

#
# Imports
#

import json
import os.path
import re
import sys
import time
import traceback
import urllib.request, urllib.error, urllib.parse
from email.utils import parsedate_tz

#
# Global variables
#

url_pfx = 'https://www.wireshark.org/download/'
version_info = {
    'generator':   os.path.basename(__file__),
    'stable':           '4.0.4',
    'oldstable':        '3.6.12',
    'development':      None,
    #'development':      '4.0.0rc2',
    # 'stable_log':       '0.0.0',
    # 'oldstable_log':    '0.0.0',
    # 'development_log':  '0.0.0',
    # The default prefix for each of the downloads below. fill_dl.js
    # will replace this with the nearest mirror.
    'download_prefix':  'https://2.na.dl.wireshark.org',
    'wireshark-macos-arm64': {
        'stable': { 'pub_date': 'unknown' },
        'oldstable': { 'pub_date': 'unknown' },
        'development': { 'pub_date': 'unknown' }
    },
    'wireshark-macos-x86-64': {
        'stable': { 'pub_date': 'unknown' },
        'oldstable': { 'pub_date': 'unknown' },
        'development': { 'pub_date': 'unknown' }
    },
    'wireshark-windows-x86': {
        'stable': { 'pub_date': None },
        'oldstable': { 'pub_date': 'unknown' },
        'development': { 'pub_date': None }
    },
    'wireshark-windows-x86-64': {
        'stable': { 'pub_date': 'unknown' },
        'oldstable': { 'pub_date': 'unknown' },
        'development': { 'pub_date': 'unknown' }
    },
}

#
# Functions
#

def get_installer_info(dl_dir, installer):
    download_path = f'{dl_dir}/{installer}'
    req = urllib.request.Request(f'{url_pfx}{download_path}')
    req.get_method = lambda : 'HEAD'
    resp = urllib.request.urlopen(req)
    headers = dict(resp.info())
    content_length = int(headers['Content-Length'])
    last_modified = headers['Last-Modified']
    print(f'Got {last_modified}, {content_length} bytes for {installer}')
    return {
        'bytes': content_length,
        'download_path': download_path,
        'pub_date': last_modified,
    }


# 37:		<Program_Version>{{ versions.stable }}</Program_Version>
# 38:		<Program_Release_Year>{{ versions.stable_winintel64_date|date('%Y') }}</Program_Release_Year>
# 39:		<Program_Release_Month>{{ versions.stable_winintel64_date|date('%m') }}</Program_Release_Month>
# 40:		<Program_Release_Day>{{ versions.stable_winintel64_date|date('%d') }}</Program_Release_Day>
# 54:			<File_Size_Bytes>{{ versions.stable_winintel64_bytes }}</File_Size_Bytes>
# 55:			<File_Size_K>{{ versions.stable_winintel64_kilobytes }}</File_Size_K>
# 56:			<File_Size_MB>{{ versions.stable_winintel64_megabytes }}</File_Size_MB>
# 87:			<Primary_Download_URL>https://www.wireshark.org/download/win64/all-versions/Wireshark-win64-{{ versions.stable }}.exe</Primary_Download_URL>
# 88:			<Secondary_Download_URL>https://1.na.dl.wireshark.org/win64/all-versions/Wireshark-win64-{{ versions.stable }}.exe</Secondary_Download_URL>
# 89:			<Additional_Download_URL_1>https://2.na.dl.wireshark.org/win64/all-versions/Wireshark-win64-{{ versions.stable }}.exe</Additional_Download_URL_1>
def update_pad_xml():
    top_dir = os.path.normpath(os.path.join(os.path.dirname(__file__), '..'))
    lines = ''
    pub_time = parsedate_tz(version_info['wireshark-windows-x86-64']['stable']['pub_date'])
    pub_year = pub_time[0]
    pub_month = pub_time[1]
    pub_day = pub_time[2]
    size_bytes = version_info['wireshark-windows-x86-64']['stable']['bytes']
    download_file = os.path.split(version_info['wireshark-windows-x86-64']['stable']['download_path'])[1]
    substitutions = (
        { 'tag': 'Program_Version', 'repl': version_info['stable'] },
        { 'tag': 'Program_Release_Year', 'repl': pub_year },
        { 'tag': 'Program_Release_Month', 'repl': pub_month },
        { 'tag': 'Program_Release_Day', 'repl': pub_day },
        { 'tag': 'File_Size_Bytes', 'repl': size_bytes },
        { 'tag': 'File_Size_K', 'repl': f'{size_bytes / 1024:.2f}' },
        { 'tag': 'File_Size_MB', 'repl': f'{size_bytes / 1024 / 1024:.2f}' },
        { 'tag': 'Primary_Download_URL', 'repl': 'https://www.wireshark.org/download/win64/all-versions/' + download_file },
        { 'tag': 'Secondary_Download_URL', 'repl': 'https://1.na.dl.wireshark.org/win64/all-versions/' + download_file },
        { 'tag': 'Additional_Download_URL_1', 'repl': 'https://2.na.dl.wireshark.org/win64/all-versions/' + download_file },
    )

    with open(os.path.join(top_dir, 'public', 'wireshark-pad.xml'), 'r') as pad_xml_f:
        for line in pad_xml_f:
            for sub in substitutions:
                pattern = rf'(?P<open>.*?<{sub["tag"]}>).+?(?P<close></{sub["tag"]}>.*)'
                repl = rf'\g<open>{sub["repl"]}\g<close>'
                line = re.sub(pattern, repl, line)
            lines += line

    with open(os.path.join(top_dir, 'public', 'wireshark-pad.xml'), 'w') as pad_xml_f:
        pad_xml_f.write(lines)
        print('\nUpdated wireshark-pad.xml')


# The server returns GMT dates. We might want to add a local-fudged time value.
def main():
    try:
        installer = f"Wireshark-win64-{version_info['stable']}.exe"
        version_info['wireshark-windows-x86-64']['stable'].update(get_installer_info('win64', installer))

        installer = f"Wireshark%20{version_info['stable']}%20Intel%2064.dmg"
        version_info['wireshark-macos-x86-64']['stable'].update(get_installer_info('osx', installer))

        installer = f"Wireshark%20{version_info['stable']}%20Arm%2064.dmg"
        version_info['wireshark-macos-arm64']['stable'].update(get_installer_info('osx', installer))

        installer = f"Wireshark-win64-{version_info['oldstable']}.exe"
        version_info['wireshark-windows-x86-64']['oldstable'].update(get_installer_info('win64', installer))

        installer = f"Wireshark%20{version_info['oldstable']}%20Intel%2064.dmg"
        version_info['wireshark-macos-x86-64']['oldstable'].update(get_installer_info('osx', installer))

        installer = f"Wireshark%20{version_info['oldstable']}%20Arm%2064.dmg"
        version_info['wireshark-macos-arm64']['oldstable'].update(get_installer_info('osx', installer))

        try:
            installer = f"Wireshark-win32-{version_info['oldstable']}.exe"
            version_info['wireshark-windows-x86']['oldstable'].update(get_installer_info('win32', installer))
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for Win32 oldstable (' + repr(version_info['oldstable']) + ')'))

        try:
            installer = f"Wireshark-win64-{version_info['development']}.exe"
            version_info['wireshark-windows-x86-64']['development'].update(get_installer_info('win64', installer))
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for Win64 development (' + repr(version_info['development']) + ')'))

        try:
            installer = f"Wireshark%20{version_info['development']}%20Intel%2064.dmg"
            version_info['wireshark-macos-x86-64']['development'].update(get_installer_info('osx', installer))
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for macOS Intel development (' + repr(version_info['development']) + ')'))

        try:
            installer = f"Wireshark%20{version_info['development']}%20Arm%2064.dmg"
            version_info['wireshark-macos-arm64']['development'].update(get_installer_info('osx', installer))
        except (TypeError, urllib.error.HTTPError):
            print(('= No date for macOS Arm development (' + repr(version_info['development']) + ')'))

    except:
        traceback.print_exc()
        return 1

    version_path = os.path.join(os.path.dirname(__file__), '..', 'src', 'components', 'Download', 'Versions.json')
    with open (version_path, 'w') as vj:
        json.dump(version_info, vj, sort_keys=True, indent=4)
        print('\nUpdated Versions.json')

    update_pad_xml()

    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
