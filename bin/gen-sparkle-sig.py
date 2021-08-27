#!/usr/bin/env python3
'''\
gen-sparkle-sig.py - Generate Sparkle signatures for the latest release.
'''

#
# Imports
#

import hashlib
import importlib
import os.path
import shutil
import subprocess
import sys
import tempfile
import urllib.request

#
# Globals
#

dl_pfx = 'https://www.wireshark.org/download'
version_info = importlib.import_module("get-version-info").version_info

#
# Functions
#

def main():
    version_path = os.path.join(os.path.dirname(__file__), '..', 'site', '_templates')
    macos64_dmg = 'Wireshark%20{}%20Intel%2064.dmg'.format(version_info['stable'])
    sig_info = {
        'dmg' : macos64_dmg,
        'generator': os.path.basename(__file__),
        'stable_macosintel64_eddsa': '',
        'stable_macosintel64_sha256': '',
    }

    macos64_url = '{}/osx/{}'.format(dl_pfx, macos64_dmg)
    dmg_sha256 = hashlib.sha256()
    with urllib.request.urlopen(macos64_url) as response:
        with tempfile.NamedTemporaryFile(prefix=macos64_dmg+'.', delete=False) as macos64_tmp:
            print('Downloading {}\n  to {}'.format(macos64_url, macos64_tmp.name))
            while True:
                dmg_data = response.read(2**20)
                if not dmg_data: break
                dmg_sha256.update(dmg_data)
                macos64_tmp.write(dmg_data)

            macos64_tmp.flush()
            su_cmd = subprocess.run(['sign_update', macos64_tmp.name],
                capture_output=True,
                encoding='UTF-8'
                )
            sig_info['stable_macosintel64_eddsa'] = su_cmd.stdout.strip()
            sig_info['stable_macosintel64_sha256'] = dmg_sha256.hexdigest()
            print('''
%(dmg)s:
  Signature : %(stable_macosintel64_eddsa)s
  SHA256    : %(stable_macosintel64_sha256)s
''' % sig_info)

    content = u'''\
{#
    Sparkle definitions and macros
    = Do not edit =
    Automatically generated using %(generator)s
#}

{%% set stable_macosintel64_eddsa = '%(stable_macosintel64_eddsa)s' %%}
{%% set stable_macosintel64_sha256 = '%(stable_macosintel64_sha256)s' %%}
''' % sig_info

    with open(os.path.join(version_path, 'signatures.html'), 'w') as sig_info_f:
        sig_info_f.write(content)
    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
