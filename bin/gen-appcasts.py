#!/usr/bin/env python3
'''\
gen-appcasts.py - Generate signed Sparkle Appcasts for the latest release.
'''

#
# Imports
#

import argparse
import importlib
import json
import os.path
import sys

from enum import Enum
from string import Template

#
# Globals
#

Flavor = Enum('Flavor', ['Wireshark', 'Stratoshark'])
dl_pfx = 'https://www.wireshark.org/download'
version_info = importlib.import_module("get-version-info").version_info
# https://github.com/sparkle-project/Sparkle/blob/2.x/Resources/SampleAppcast.xml
appcast_tmpl = Template('''\
<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0" xmlns:sparkle="http://www.andymatuschak.org/xml-namespaces/sparkle">
<channel>
  <title>${cap_flavor} ${channel_title} Release</title>
  <link>${link}</link>
  <description>The latest ${channel} release of ${cap_flavor}.</description>
  <language>en</language>
${items}\
</channel>
</rss>
''')
macos_item_tmpl = Template('''\
  <item>
    <title>Version ${version}</title>
    <sparkle:minimumSystemVersion>${min_system_version}</sparkle:minimumSystemVersion>
    <pubDate>${pub_date}</pubDate>
    <sparkle:releaseNotesLink>https://www.wireshark.org/update/relnotes/${lower_flavor}-${version}.html</sparkle:releaseNotesLink>
    <enclosure
      url="${download_prefix}/${download_path}"
      sparkle:version="${version}" sparkle:shortVersionString="${version}"
      ${sparkle_signature}
      type="application/octet-stream"/>
      <!-- SHA256: ${installer_sha256} -->
  </item>
''')
windows_item_tmpl = Template('''\
  <item>
    <title>Version ${version}</title>
    <sparkle:releaseNotesLink>https://www.wireshark.org/update/relnotes/${lower_flavor}-${version}.html</sparkle:releaseNotesLink>
    <pubDate>${pub_date}</pubDate>
    <sparkle:minimumSystemVersion>${min_system_version}</sparkle:minimumSystemVersion>
    <enclosure
      url="${download_prefix}/${download_path}"
      sparkle:version="${version}" sparkle:shortVersionString="${version}"
      length="${bytes}"
      type="application/octet-stream">
      <!-- SHA256: ${installer_sha256} -->
    </enclosure>
  </item>
''')
architectures = (
    'wireshark-macos-arm64',
    'wireshark-macos-x86-64',
    'wireshark-windows-arm64',
    'wireshark-windows-x86-64',
    'wireshark-windows-x86',
    'stratoshark-macos-arm64',
    'stratoshark-macos-x86-64',
    'stratoshark-windows-arm64',
    'stratoshark-windows-x86-64',
)


#
# Classes
#

#
# Functions
#

def main():
    channel = 'stable'
    top_level = os.path.normpath(os.path.join(os.path.dirname(__file__), '..'))
    json_path = os.path.join(top_level, 'site', 'src', 'assets', 'json')

    parser = argparse.ArgumentParser(description='Generate Sparkle signatures.')
    parser.add_argument('-d', '--development', action='store_true', help='Sign the development version.')
    args = parser.parse_args()

    if args.development:
        channel = 'development'

    with open(os.path.join(json_path, 'Versions.json'), 'r') as key_f:
        versions = json.load(key_f)

    # XXX We should update these automatically.
    versions['wireshark-macos-arm64']['development']['min_system_version'] = '12.0.0' # Qt 6.9.3
    versions['wireshark-macos-arm64']['stable']['min_system_version'] = '12.0.0' # Qt 6.9.3
    versions['wireshark-macos-arm64']['oldstable']['min_system_version'] = '11.0.0' # Qt 6.2.4
    versions['wireshark-macos-arm64']['oldoldstable']['min_system_version'] = '11.0.0' # Qt 5.15.3

    versions['wireshark-macos-x86-64']['development']['min_system_version'] = '12.0.0' # Qt 6.9.3
    versions['wireshark-macos-x86-64']['stable']['min_system_version'] = '12.0.0' # Qt 6.9.3
    versions['wireshark-macos-x86-64']['oldstable']['min_system_version'] = '11.0.0' # Qt 6.5.3
    versions['wireshark-macos-x86-64']['oldoldstable']['min_system_version'] = '10.14.0' # Qt 6.2.4

    versions['wireshark-windows-arm64']['development']['min_system_version'] = '10.0.0' # Qt 6.5.3
    versions['wireshark-windows-arm64']['stable']['min_system_version'] = '10.0.0' # Qt 6.5.3
    versions['wireshark-windows-arm64']['oldstable']['min_system_version'] = '10.0.0' # Qt 6.5.3

    versions['wireshark-windows-x86-64']['development']['min_system_version'] = '10.0.0' # Qt 6.5.3
    versions['wireshark-windows-x86-64']['stable']['min_system_version'] = '10.0.0' # Qt 6.5.3
    versions['wireshark-windows-x86-64']['oldstable']['min_system_version'] = '10.0.0' # Qt 6.5.3
    versions['wireshark-windows-x86-64']['oldoldstable']['min_system_version'] = '10.0.0' # Qt 6.5.3

    versions['wireshark-windows-x86']['oldoldstable']['min_system_version'] = '6.1.0' # Qt 5.15.2

    versions['stratoshark-macos-arm64']['development']['min_system_version'] = '11.0.0' # Qt 6.5.3
    versions['stratoshark-macos-x86-64']['development']['min_system_version'] = '11.0.0' # Qt 6.5.3
    versions['stratoshark-windows-arm64']['development']['min_system_version'] = '10.0.0' # Qt 6.5.3
    versions['stratoshark-windows-x86-64']['development']['min_system_version'] = '10.0.0' # Qt 6.5.3

    appcast_init = {
        'stable': {
            'channel': 'stable',
            'channel_title': 'Stable',
            'link': 'https://www.wireshark.org/download.html',
        },
        'development': {
            'channel': 'development',
            'channel_title': 'Development',
            'link': 'https://www.wireshark.org/development.html',
        },
    }

    # This determines which <item> tags are listed in each Appcast
    # XXX We should fill this in automatically.
    channel_items = {
        'stable': {
            'wireshark-macos-arm64': ['stable'],
            'wireshark-macos-x86-64': ['stable', 'oldstable'],
            'wireshark-windows-arm64': ['stable'],
            'wireshark-windows-x86-64': ['stable', 'oldoldstable'],
            'stratoshark-macos-arm64': ['development'],
            'stratoshark-macos-x86-64': ['development'],
            'stratoshark-windows-arm64': ['development'],
            'stratoshark-windows-x86-64': ['development'],
        }
    }

    if versions['development'] is None or versions['development'] == versions['stable']:
        channel_items['development'] = channel_items['stable']
    else:
        channel_items['development'] = {
            'wireshark-macos-arm64': ['development'],
            'wireshark-macos-x86-64': ['development', 'oldstable'],
            'wireshark-windows-arm64': ['development'],
            'wireshark-windows-x86-64': ['development'],
            'stratoshark-macos-arm64': ['development'],
            'stratoshark-macos-x86-64': ['development'],
            'stratoshark-windows-arm64': ['development'],
            'stratoshark-windows-x86-64': ['development'],
        }

    for channel in channel_items:
        print(f'Generating {channel} Appcasts')
        for arch in channel_items[channel]:
            item_tmpl = windows_item_tmpl if 'windows' in arch else macos_item_tmpl
            flavor = Flavor.Wireshark if arch.startswith('wireshark-') else Flavor.Stratoshark

            appcast_info = appcast_init[channel].copy()
            appcast_info['items'] = ''
            appcast_info['cap_flavor'] = flavor.name

            installer_versions = []
            for item_version in channel_items[channel][arch]:
                item_info = appcast_init[channel].copy()
                item_info.update(versions[arch][item_version])
                item_info.update({
                    'download_prefix': versions['download_prefix'],
                    'version': versions[item_version],
                    'lower_flavor': flavor.name.lower(),
                })
                if flavor == Flavor.Stratoshark:
                    item_info['version'] = versions['ss_development']
                installer_versions.append(f'w {versions[item_version]} sys {item_info["min_system_version"]}')

                try:
                    appcast_info['items'] += item_tmpl.substitute(item_info)
                except KeyError as e:
                    sys.stderr.write(f'Missing key {e.args[0]} in {channel} {arch} {item_version}:\n{repr(appcast_info)}')
                    sys.exit(1)

            print(f'  {arch} ({", ".join(installer_versions)})')
            with open(os.path.join(top_level, 'site', 'update', 'staging', arch, f'{channel}.xml'), 'w') as appcast_f:
                try:
                    appcast_f.write(appcast_tmpl.substitute(appcast_info))
                except KeyError as e:
                    sys.stderr.write(f'Missing key {e.args[0]} in:\n{repr(appcast_info)}')
                    sys.exit(1)

#
# On with the show
#

if __name__ == "__main__":
    sys.exit(main())
