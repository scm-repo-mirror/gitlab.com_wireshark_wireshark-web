#!/usr/bin/env python3
'''\
gen-sparkle-sig.py - Generate Sparkle signatures for the latest release.
'''

#
# Imports
#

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
    version_path = os.path.join(os.path.dirname(__file__), '..', '_templates')
    sig_info = {
        'stable_macos64': '',
        'generator': os.path.basename(__file__)
    }

    macos64_dmg = 'Wireshark {} Intel 64.dmg'.format(version_info['stable'])
    macos64_url = '{}/osx/{}'.format(dl_pfx, macos64_dmg)
    with urllib.request.urlopen(macos64_url) as response:
        with tempfile.NamedTemporaryFile(prefix=macos64_dmg+'.', delete=False) as macos64_tmp:
            print('Downloading {}\n  to {}'.format(macos64_url, macos64_tmp.name))
            shutil.copyfileobj(response, macos64_tmp)

            print('Generating signature for {}'.format(macos64_dmg))
            macos64_tmp.flush()
            su_cmd = subprocess.run(['sign_update', macos64_tmp.name],
                capture_output=True,
                encoding='UTF-8'
                )
            sig_info['stable_macos64'] = su_cmd.stdout.strip()

    content = u'''\
{#
    Sparkle definitions and macros
    = Do not edit =
    Automatically generated using %(generator)s
#}

{%% set stable_macos64 = '%(stable_macos64)s' %%}
''' % sig_info

    with open(os.path.join(version_path, 'signatures.html'), 'w') as sig_info_f:
        sig_info_f.write(content)
    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
