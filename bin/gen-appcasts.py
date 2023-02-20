#!/usr/bin/env python3
'''\
gen-appcasts.py - Generate signed Sparkle Appcasts for the latest release.
'''

#
# Imports
#

import argparse
import hashlib
import importlib
import json
import os.path
import re
import subprocess
import sys
import tempfile
import urllib.request

from enum import Enum
from string import Template

#
# Globals
#

dl_pfx = 'https://www.wireshark.org/download'
version_info = importlib.import_module("get-version-info").version_info
# https://github.com/sparkle-project/Sparkle/blob/2.x/Resources/SampleAppcast.xml
macos_tmpl = Template('''\
<?xml version="1.0" encoding="utf-8"?>
<rss xmlns:sparkle="http://www.andymatuschak.org/xml-namespaces/sparkle" version="2.0">
<channel>
  <title>Wireshark ${channel_title} Release</title>
  <link>${link}</link>
  <description>The latest ${channel} release of Wireshark.</description>
  <item>
    <title>Version ${version}</title>
    <sparkle:minimumSystemVersion>${min_system_version}</sparkle:minimumSystemVersion>
    <pubDate>${pub_date}</pubDate>
    <sparkle:releaseNotesLink>https://www.wireshark.org/update/relnotes/wireshark-${version}.html</sparkle:releaseNotesLink>
    <enclosure
${enclosure}
      type="application/octet-stream"/>
      <!-- SHA256: ${sha256} -->
  </item>
</channel>
</rss>
''')
windows_tmpl = Template('''\
<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0" xmlns:sparkle="http://www.andymatuschak.org/xml-namespaces/sparkle">
<channel>
  <title>Wireshark ${channel_title} Release</title>
  <link>${link}</link>
  <description>The latest ${channel} release of Wireshark.</description>
  <language>en</language>
  <item>
    <title>Version ${version}</title>
    <sparkle:releaseNotesLink>https://www.wireshark.org/update/relnotes/wireshark-${version}.html</sparkle:releaseNotesLink>
    <pubDate>${pub_date}</pubDate>
    <enclosure
${enclosure}
      type="application/octet-stream">
    </enclosure>
  </item>
</channel>
</rss>
''')

#
# Classes
#

class Channel(Enum):
    STABLE = 1
    DEVELOPMENT = 2

#
# Functions
#

def main():
    channel = 'stable'
    top_level = os.path.normpath(os.path.join(os.path.dirname(__file__), '..'))
    # version_path = os.path.join(os.path.dirname(__file__), '..', 'site', '_templates')
    component_path = os.path.join(top_level, 'src', 'components', 'Download')

    parser = argparse.ArgumentParser(description='Generate Sparkle signatures.')
    parser.add_argument('-d', '--development', action='store_true', help='Sign the development version.')
    args = parser.parse_args()

    if args.development:
        channel = 'development'

    dmg_version = version_info[channel]

    with open(os.path.join(component_path, 'Versions.json'), 'r') as key_f:
        versions = json.load(key_f)

    # Update SparkleSignatures.json
    with open(os.path.join(component_path, 'SparkleSignatures.json'), 'r') as sig_f:
        signatures = json.load(sig_f)
    signatures['generator'] = os.path.basename(__file__)

    macos_architectures = ('Arm', 'Intel')
    # macos_architectures = ()
    for arch in macos_architectures:
        if arch == 'Arm':
            sparkle_arch = 'wireshark-macos-arm64'
        else:
            sparkle_arch = 'wireshark-macos-x86-64'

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
                signatures[sparkle_arch][channel]['eddsa'] = su_cmd.stdout.strip()
                signatures[sparkle_arch][channel]['sha256'] = dmg_sha256.hexdigest()

        print(f'''
{dmg}:
  Signature : {signatures[sparkle_arch][channel]['eddsa']}
  SHA256    : {signatures[sparkle_arch][channel]['sha256']}
''')

    # XXX We should update this automatically.
    signatures['wireshark-macos-arm64']['stable']['min_system_version'] = '11.0'
    signatures['wireshark-macos-x86-64']['stable']['min_system_version'] = '10.12'
    signatures['wireshark-macos-arm64']['development']['min_system_version'] = '11.0'
    signatures['wireshark-macos-x86-64']['development']['min_system_version'] = '10.13'

    with open(os.path.join(component_path, 'SparkleSignatures.json'), 'w') as sig_f:
        sig_f.write(json.dumps(signatures, indent=2))
    print('Updated SparkleSignatures.json\n')

    appcast_init = {
        Channel.STABLE: {
            'channel': 'stable',
            'channel_title': 'Stable',
            'link': 'https://www.wireshark.org/download.html',
        },
        Channel.DEVELOPMENT: {
            'channel': 'development',
            'channel_title': 'Development',
            'link': 'https://www.wireshark.org/development.html',
        },
    }

    sparkle_arch_to_version_arch = {
        'wireshark-macos-arm64': 'macosarm64',
        'wireshark-macos-x86-64': 'macosintel64',
        'wireshark-windows-x86': 'winintel32',
        'wireshark-windows-x86-64': 'winintel64',
    }

    sparkle_arch_to_download_arch = {
        'wireshark-macos-arm64': 'Arm',
        'wireshark-macos-x86-64': 'Intel',
        'wireshark-windows-x86': 'win32',
        'wireshark-windows-x86-64': 'win64',
    }

    for sparkle_arch in sparkle_arch_to_version_arch.keys():
        is_oldstable = sparkle_arch == 'wireshark-windows-x86'
        stable_info = appcast_init[Channel.STABLE].copy()
        old_pfx = ''
        if is_oldstable:
            old_pfx = 'old'
        key_pfx = f'stable_{sparkle_arch_to_version_arch[sparkle_arch]}_'
        key_pfx = old_pfx + key_pfx
        stable_info.update({
            'pub_date': versions[key_pfx + 'rfc2822date'],
            'version': versions[old_pfx + 'stable'],
        })

        try:
            stable_info.update(signatures[sparkle_arch]['stable'])
        except KeyError:
            pass

        download_arch = sparkle_arch_to_download_arch[sparkle_arch]

        if 'macos' in sparkle_arch:
            appcast_tmpl = macos_tmpl
            stable_info['enclosure'] = f'''\
      url="{versions["download_prefix"]}/osx/Wireshark%20{versions["stable"]}%20{download_arch}%2064.dmg"
      sparkle:version="{versions["stable"]}" sparkle:shortVersionString="{versions["stable"]}"
      {stable_info["eddsa"]}\
'''
        else:
            appcast_tmpl = windows_tmpl
            version = versions[old_pfx + 'stable']
            stable_info['enclosure'] = f'''\
      url="{versions["download_prefix"]}/{download_arch}/Wireshark-{download_arch}-{version}.exe"
      sparkle:version="{version}" sparkle:shortVersionString="{version}"
      length="{versions[key_pfx + "bytes"]}"\
'''

        if is_oldstable:
            development_info = stable_info.copy()
        elif versions['development'] is None:
            development_info = stable_info.copy()
            development_info.update(appcast_init[Channel.DEVELOPMENT])
        else:
            development_info = appcast_init[Channel.DEVELOPMENT].copy()
            key_pfx = f'devlopment_{sparkle_arch_to_version_arch[sparkle_arch]}_'
            development_info.update({
                'pub_date': versions[key_pfx + 'rfc2822date'],
                'version': versions['development'],
            })
            try:
                stable_info.update(signatures[sparkle_arch]['development'])
            except KeyError:
                pass

            if 'macos' in sparkle_arch:
                development_info['enclosure'] = f'''\
      url="{versions["download_prefix"]}/osx/Wireshark%20{versions["development"]}%20Arm%2064.dmg"
      sparkle:version="{versions["development"]}" sparkle:shortVersionString="{versions["development"]}"
      {stable_info["eddsa"]}\
'''
            else:
                appcast_tmpl = windows_tmpl
                stable_info['enclosure'] = f'''\
        url="{versions["download_prefix"]}/{download_arch}/Wireshark-{download_arch}-{versions["stable"]}.exe"
        sparkle:version="{versions["development"]}" sparkle:shortVersionString="{versions["development"]}"\
    '''

        with open(os.path.join(top_level, 'update', 'staging', sparkle_arch, f'stable.xml'), 'w') as appcast_f:
            appcast_f.write(appcast_tmpl.substitute(stable_info))

        with open(os.path.join(top_level, 'update', 'staging', sparkle_arch, f'development.xml'), 'w') as appcast_f:
            appcast_f.write(appcast_tmpl.substitute(development_info))

    return 0

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
