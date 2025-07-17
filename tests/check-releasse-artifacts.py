#!/usr/bin/env python3

# check_release_artifacts
# https://sparkle-project.org/documentation/
# https://assets.nagios.com/downloads/nagioscore/docs/nagioscore/3/en/pluginapi.html
'''\
Make sure the Appcast XML updates and other artifacts that we publish
(particularly the ones that we manually update) have the correct version
information.
'''

import re
import urllib.request

STATUS_OK = 0
STATUS_CRITICAL = 2

req_headers = {
    'User-Agent': 'Wireshark check_release_artifacts',
    'Cache-Control': 'max-age=0',
}

def exit_status(status, message):
    stat_pfx = {STATUS_OK: 'OK', STATUS_CRITICAL: 'CRITICAL'}
    print (stat_pfx[status], message)
    exit(status)

def get_appcast_version():
    url = 'https://www.wireshark.org/update/0/Wireshark/0.0.0/Windows/x86-64/en-US/stable.xml'

    try:
        req = urllib.request.Request(url, headers=req_headers)
        response = urllib.request.urlopen(req)
        body = response.read().decode('UTF-8', 'replace')
    except:
        return (STATUS_CRITICAL, 'Error opening Appcast XML URL {}'.format(url))

    version_m = re.search('sparkle:version="([^"]+)"', body, re.IGNORECASE)
    if not (version_m and len(version_m.groups()) > 0):
        return (STATUS_CRITICAL, 'Unable to get stable version from '.format(url))

    appcast_version = version_m.group(1)
    return(STATUS_OK, appcast_version)

def check_appcast(platform, stable_version):
    url = 'https://www.wireshark.org/update/0/Wireshark/{}/{}/en-US/stable.xml'.format(stable_version, platform)

    try:
        req = urllib.request.Request(url, headers=req_headers)
        response = urllib.request.urlopen(req)
        body = response.read().decode('UTF-8', 'replace')
    except:
        return (STATUS_CRITICAL, 'Error opening {} Appcast URL {}'.format(platform, url))

    relnote_m = re.search('<sparkle:releaseNotesLink>(.+)</sparkle:releaseNotesLink>', body, re.IGNORECASE)
    if relnote_m and len(relnote_m.groups()) > 0:
        url = relnote_m.group(1)
        if not stable_version in url:
            return (STATUS_CRITICAL, '{} stable Appcast release note {} differs from stable version {}'.format(platform, url, stable_version))
        try:
            req = urllib.request.Request(url, headers=req_headers, method='HEAD')
            response = urllib.request.urlopen(req)
        except:
            return (STATUS_CRITICAL, 'Error opening {} release note URL {}'.format(platform, url))
    else:
        return (STATUS_CRITICAL, '{} release note information not found'.format(platform))

    update_m = re.search(r'<enclosure\s+url="([^"]+)"', body, re.IGNORECASE)
    if update_m and len(update_m.groups()) > 0:
        url = update_m.group(1)
        if not stable_version in url:
            return (STATUS_CRITICAL, 'Stable version {} differs from download version {}'.format(stable_version, url))
        try:
            req = urllib.request.Request(url, headers=req_headers, method='HEAD')
            response = urllib.request.urlopen(req)
        except:
            return (STATUS_CRITICAL, 'Error opening {} stable version URL {}'.format(platform, url))
    else:
        return (STATUS_CRITICAL, '{} update information not found'.format(platform))

    try:
        url = 'https://www.wireshark.org/docs/relnotes/wireshark-{}.html'.format(stable_version)
        req = urllib.request.Request(url, headers=req_headers, method='HEAD')
        response = urllib.request.urlopen(req)
    except:
        return (STATUS_CRITICAL, 'Error opening {} doc release note URL {}'.format(platform, url))

    version_m = re.search('sparkle:version="([^"]+)"', body, re.IGNORECASE)
    if not (version_m and len(version_m.groups()) > 0):
        return (STATUS_CRITICAL, '{} version information not found'.format(platform))
    sparkle_version = version_m.group(1)
    if stable_version != sparkle_version:
        return (STATUS_CRITICAL, 'Stable version {} differs from sparkle version {}'.format(stable_version, sparkle_version))

    return(STATUS_OK, '{}:{}'.format(platform, sparkle_version))


def check_news(stable_version):
    url = 'https://www.wireshark.org/news/'

    try:
        req = urllib.request.Request(url, headers=req_headers)
        response = urllib.request.urlopen(req)
        body = response.read().decode('UTF-8', 'replace')
    except:
        return (STATUS_CRITICAL, 'Error opening news URL {}'.format(url))

    found_versions = re.findall(r'Wireshark\s+([\d.]+).* Released', body)

    if not stable_version in found_versions:
        return (STATUS_CRITICAL, f'Stable version {stable_version} not found on news page')

    return(STATUS_OK, 'news:{}'.format(stable_version))


def check_dfref(stable_version):
    url = 'https://www.wireshark.org/docs/dfref/'

    try:
        req = urllib.request.Request(url, headers=req_headers)
        response = urllib.request.urlopen(req)
        body = response.read().decode('UTF-8', 'replace')
    except:
        return (STATUS_CRITICAL, 'Error opening display filter reference URL {}'.format(url))

    version_m = re.search(r'as\s+of\s+version\s+(.*)\)', body)
    if not (version_m and len(version_m.groups()) > 0):
        return (STATUS_CRITICAL, 'Unable to get display filter reference version from '.format(url))

    dfref_version = version_m.group(1)
    if stable_version != dfref_version:
        return (STATUS_CRITICAL, 'Stable version {} differs from display filter reference version {}'.format(stable_version, dfref_version))

    return(STATUS_OK, 'dfref:{}'.format(dfref_version))


def main():
    update_platforms = (
        'macOS/arm64',
        'macOS/x86-64',
        'Windows/x86-64',
        'Windows/arm64',
    )

    (code, ver_msg) = get_appcast_version()
    if code != STATUS_OK:
        exit_status(code, ver_msg)

    version_info = []

    for platform in update_platforms:
        (code, message) = check_appcast(platform, ver_msg)
        if code != STATUS_OK:
            exit_status(code, message)
        else:
            version_info.append(message)

    (code, message) = check_news(ver_msg)
    if code != STATUS_OK:
        exit_status(code, message)
    else:
        version_info.append(message)

    (code, message) = check_dfref(ver_msg)
    if code != STATUS_OK:
        exit_status(code, message)
    else:
        version_info.append(message)

    exit_status(STATUS_OK, ', '.join(version_info))

if __name__ == '__main__':
    main()
