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
        print('Updated Versions.json\n')

    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
