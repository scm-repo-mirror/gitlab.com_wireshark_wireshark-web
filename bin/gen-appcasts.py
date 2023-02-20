#!/usr/bin/env python3
'''\
gen-sparkle-sig.py - Generate Sparkle signatures for the latest release.
'''

#
# Imports
#

import argparse
import hashlib
import importlib
import os.path
import re
import subprocess
import sys
import tempfile
import urllib.request

# To do:
# - Minimum macOS versions

#
# Globals
#

dl_pfx = 'https://www.wireshark.org/download'
version_info = importlib.import_module("get-version-info").version_info

#
# Functions
#

def main():
    architectures = ['Intel']
    channel = 'stable'
    version_path = os.path.join(os.path.dirname(__file__), '..', 'site', '_templates')
    sig_info = {
        'generator': os.path.basename(__file__),
    }

    parser = argparse.ArgumentParser(description='Generate Sparkle signatures.')
    parser.add_argument('-d', '--development', action='store_true', help='Sign the development version.')
    args = parser.parse_args()

    if args.development:
        channel = 'development'

    dmg_version = version_info[channel]
    major_minor = list(map(int, dmg_version.split('.')[:2]))
    if major_minor >= [3, 6]:
        architectures.append('Arm')

    with open(os.path.join(version_path, 'signatures.html'), 'r') as sig_f:
        for line in sig_f:
            m = re.search(r"{% *set +(\w+) *= *'([^']+)' *%}", line)
            if m:
                sig_info[m.group(1)] = m.group(2)

    for arch in architectures:
        arch_lower = arch.lower()
        dmg = 'Wireshark%20{}%20{}%2064.dmg'.format(dmg_version, arch)

        dmg_url = '{}/osx/{}'.format(dl_pfx, dmg)
        dmg_sha256 = hashlib.sha256()
        with urllib.request.urlopen(dmg_url) as response:
            with tempfile.NamedTemporaryFile(prefix=dmg+'.', delete=False) as dmg_tmp:
                print('Downloading {}\n  to {}'.format(dmg_url, dmg_tmp.name))
                while True:
                    dmg_data = response.read(2**20)
                    if not dmg_data: break
                    dmg_sha256.update(dmg_data)
                    dmg_tmp.write(dmg_data)

                dmg_tmp.flush()
                su_cmd = subprocess.run(['sign_update', dmg_tmp.name],
                    capture_output=True,
                    encoding='UTF-8'
                    )
                sig_info[f'{channel}_macos{arch_lower}64_eddsa'] = su_cmd.stdout.strip()
                sig_info[f'{channel}_macos{arch_lower}64_sha256'] = dmg_sha256.hexdigest()

        print(f'''
{dmg}:
  Signature : {sig_info[f'{channel}_macos{arch_lower}64_eddsa']}
  SHA256    : {sig_info[f'{channel}_macos{arch_lower}64_sha256']}
''')

    content = u'''\
{#
    Sparkle definitions and macros
    = Do not edit =
    Automatically generated using %(generator)s
#}

{%% set stable_macosintel64_eddsa = '%(stable_macosintel64_eddsa)s' %%}
{%% set stable_macosintel64_sha256 = '%(stable_macosintel64_sha256)s' %%}
{%% set stable_macosintel64_min_version = '10.12' %%}

{%% set stable_macosarm64_eddsa = '%(stable_macosarm64_eddsa)s' %%}
{%% set stable_macosarm64_sha256 = '%(stable_macosarm64_sha256)s' %%}
{%% set stable_macosarm64_min_version = '11.0' %%}

{%% set development_macosintel64_eddsa = '%(development_macosintel64_eddsa)s' %%}
{%% set development_macosintel64_sha256 = '%(development_macosintel64_sha256)s' %%}
{%% set development_macosintel64_min_version = '10.13' %%}

{%% set development_macosarm64_eddsa = '%(development_macosarm64_eddsa)s' %%}
{%% set development_macosarm64_sha256 = '%(development_macosarm64_sha256)s' %%}
{%% set development_macosarm64_min_version = '11.0' %%}
''' % (sig_info)

    with open(os.path.join(version_path, 'signatures.html'), 'w') as sig_f:
        sig_f.write(content)
    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
