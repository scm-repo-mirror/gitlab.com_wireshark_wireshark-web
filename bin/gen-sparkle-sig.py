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
    sig_info = {}
    sig_info = {
        'generator': os.path.basename(__file__),
        'stable_eddsa': '',
        'stable_sha256': '',
    }
    content = u'''\
{#
    Sparkle definitions and macros
    = Do not edit =
    Automatically generated using %(generator)s
#}
''' % (sig_info)

    if version_info['stable'] == '3.6.0':
        sys.stderr.print("Remember to add Arm for the 3.6.0 release.\n")
        sys.exit(1)

    for arch in ['Intel']:
        arch_lower = arch.lower()
        sig_info['dmg'] = 'Wireshark%20{}%20{}%2064.dmg'.format(version_info['stable'], arch)

        dmg_url = '{}/osx/{}'.format(dl_pfx, sig_info['dmg'])
        dmg_sha256 = hashlib.sha256()
        with urllib.request.urlopen(dmg_url) as response:
            with tempfile.NamedTemporaryFile(prefix=sig_info['dmg']+'.', delete=False) as dmg_tmp:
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
                sig_info['arch_lower'] = arch_lower
                sig_info['stable_eddsa'] = su_cmd.stdout.strip()
                sig_info['stable_sha256'] = dmg_sha256.hexdigest()

        print('''
%(dmg)s:
  Signature : %(stable_eddsa)s
  SHA256    : %(stable_sha256)s
''' % sig_info)

        content +='''
{%% set stable_macos%(arch_lower)s64_eddsa = '%(stable_eddsa)s' %%}
{%% set stable_macos%(arch_lower)s64_sha256 = '%(stable_sha256)s' %%}
''' % sig_info

    with open(os.path.join(version_path, 'signatures.html'), 'w') as sig_info_f:
        sig_info_f.write(content)
    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
