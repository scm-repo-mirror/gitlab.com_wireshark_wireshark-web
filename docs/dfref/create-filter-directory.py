#!/usr/bin/env python
# $Id: create-filter-directory.py,v 1.3 2005/03/29 22:51:29 gerald Exp $

#
# Imports
#

import glob
import re
import os
import locale
import pagetemplate
import sys
import profile

#
# Global variables
#

version_re = re.compile(r'dfilter-list-(\d+\.\d+\.\d+[^.]*)\.txt')
vsplit_re = re.compile(r'(\d+)\.(\d+)\.(\d+)([^.]*)')

all_versions = []
protocols = {}
tmpl_data = {}
version_cache = {}

#
# Functions
#

def version_cmp(v1, v2):
    '''
    Compare version strings.  Official release versions are three
    integers separated by periods, followed by an optional lower-case
    letter.  Examples: "0.9.15", "0.10.0a".  Throws an exception if
    either version string has the wrong format.

    Arguments:
      v1, v2: version strings

    Returns:
      <0 if v1 < v2
       0 if v1 = v2
      >0 if v1 > v2
    '''

    if not version_cache.has_key(v1):
        res = vsplit_re.match(v1)
        if res is None:
            raise ValueError
        version_cache[v1] = '%03d%03d%03d%s' % (
            int(res.group(1)),
            int(res.group(2)),
            int(res.group(3)),
            res.group(4),
            )

    if not version_cache.has_key(v2):
        res = vsplit_re.match(v2)
        if res is None:
            raise ValueError
        version_cache[v2] = '%03d%03d%03d%s' % (
            int(res.group(1)),
            int(res.group(2)),
            int(res.group(3)),
            res.group(4),
            )

    return cmp(version_cache[v1], version_cache[v2])


def version_span(version_list):
    '''
    Given a sorted list of version strings, compare it to the global
    "all_versions" list and collapse any consecutive runs.

    Arguments:
      version_list: sorted list of version strings

    Returns:
      Collapsed version string, e.g. "0.9.1 to 0.9.12, 0.10.0 to 0.10.2"
    '''
    in_span = 0
    span_list = []
    span_str = ''
    for version in all_versions:
        if version in version_list and not in_span:
            span_str = version
            in_span = 1
        elif version not in version_list and in_span:
            if version != span_str:
                span_str = span_str + ' to ' + version
            span_list.append(span_str)
            in_span = 0
    if in_span:
        if version != span_str:
            span_str = span_str + ' to ' + version
        span_list.append(span_str)
    return ', '.join(span_list)


def data_type_descr(dtype):
    '''
    Given a data type, return its name
    '''
    data_types = {
        'FT_ABSOLUTE_TIME':	'Date and time',
        'FT_BOOLEAN':	'Boolean',
        'FT_BYTES':	'Sequence of bytes',
        'FT_DOUBLE':	'Floating point (double-precision)',
        'FT_ETHER':	'Ethernet or other MAC address',
        'FT_EUI64':	'EUI64 address',
        'FT_FLOAT':	'Floating point (single-precision)',
        'FT_FRAMENUM':	'Frame number',
        'FT_GUID':	'Globally Unique Identifier',
        'FT_INT16':	'Signed integer, 2 bytes',
        'FT_INT24':	'Signed integer, 3 bytes',
        'FT_INT32':	'Signed integer, 4 bytes',
        'FT_INT64':	'Signed integer, 8 bytes',
        'FT_INT8':	'Signed integer, 1 byte',
        'FT_IPv4':	'IPv4 address',
        'FT_IPv6':	'IPv6 address',
        'FT_IPXNET':	'IPX network number',
        'FT_NONE':	'Label',
        'FT_OID':	'ASN.1 object identifier',
        'FT_PCRE':	'Compiled Perl-Compatible Regular Expression (GRegex) object',
        'FT_PROTOCOL':	'Protocol',
        'FT_RELATIVE_TIME':	'Time offset',
        'FT_STRING':	'Character string',
        'FT_STRINGZ':	'Character string',
        'FT_UINT16':	'Unsigned integer, 2 bytes',
        'FT_UINT24':	'Unsigned integer, 3 bytes',
        'FT_UINT32':	'Unsigned integer, 4 bytes',
        'FT_UINT64':	'Unsigned integer, 8 bytes',
        'FT_UINT8':	'Unsigned integer, 1 byte',
        'FT_UINT_BYTES':	'Sequence of bytes',
        'FT_UINT_STRING':	'Character string',
    }
    if data_types.has_key(dtype):
        return data_types[dtype]
    else:
        return "Unknown"

#
# Classes
#

class protocol:
    '''
    Protocol class.  Instances are stored in the "protocols" dict.
    '''
    def __init__(self, descr, name, version):
        self.descr = descr
        self.name = name
        self.versions = [version]
        self.fields = {}

    def add_version(self, descr, name, version):
        if version_cmp(version, self.versions[len(self.versions) - 1]) > 0:
            self.descr = descr
            self.name = name
        if version not in self.versions:
            self.versions.append(version)
            self.versions.sort(version_cmp)

    def add_field(self, fkey, descr, name, dtype, version):
        if not self.fields.has_key(fkey):
            self.fields[fkey] = field(descr, name, dtype, version)
        else:
            self.fields[fkey].add_field(descr, name, dtype, version)

    def path(self, ext = 'html'):
        return '%c/%s.%s' % (self.name[0].lower(), self.name.lower(), ext)

    def get_values(self, field=None):
        vals = {}
        vals['proto_descr'] = self.descr
        vals['proto_linitial'] = self.name[0].lower()
        vals['proto_uinitial'] = self.name[0].upper()
        vals['proto_name'] = self.name
        vals['proto_versions'] = version_span(self.versions)
        vals['relative_path'] = self.path()
        vals['num_fields'] = len(self.fields)
        if len(self.fields) == 1:
            vals['plurality'] = ''
        else:
            vals['plurality'] = 's'

        if field is not None:
            vals['field_descr'] = self.fields[field].descr
            vals['field_name'] = self.fields[field].name
            vals['field_data_type'] = self.fields[field].dt_descr
            vals['field_versions'] = version_span(self.fields[field].versions)
        return vals

    def has_fields(self):
        return len(self.fields) > 0


class field:
    '''
    Field class.  Instances are stored in each protocol's "fields" dict.
    '''
    def __init__(self, descr, name, dtype, version):
        self.descr = descr
        self.name = name
        self.dt_descr = data_type_descr(dtype)
        self.versions = [version]

    def add_field(self, descr, name, dtype, version):
        if version_cmp(version, self.versions[len(self.versions) - 1]) > 0:
            self.descr = descr
            self.name = name
            self.dt_descr = data_type_descr(dtype)
        if version not in self.versions:
            self.versions.append(version)
            self.versions.sort(version_cmp)

#
# Main program
#

def main():
    tmpl_data['num_protocols'] = 0
    tmpl_data['num_fields'] = 0
    tmpl_data['latest_version'] = '0.0.0'
    latest_ver_fields = 0
    latest_ver_protos = 0

    make_f = open('Makefile.dfilter', 'w')
    make_f.write('\nDFILTER_LISTS =')

    # Parse through each display filter list
    df_files = glob.glob('dfilter-list-*.txt')

    for filename in df_files:
        is_latest = False
        make_f.write('\\\n\t' + filename + '\t')
        res = version_re.match(filename)
        if res is not None:
            version = res.group(1)
            if version not in all_versions:
                all_versions.append(version)
                all_versions.sort(version_cmp)
                if (version == all_versions[len(all_versions) - 1]):
                    is_latest = True
                print 'Added version ' + version

            if is_latest:
                tmpl_data['latest_version'] = all_versions[len(all_versions) - 1]
                latest_ver_fields = 0
                latest_ver_protos = 0
            line_num = 0
            dump_f = open(filename, 'r')
            for line in dump_f.readlines():
                line_num += 1
                line = line.strip()
                parts = line.split('\t')
                if parts[0] == 'P':
                    descr = parts[1]
                    name = parts[2]
                    pkey = parts[2].lower()
                    if not protocols.has_key(pkey):
                        protocols[pkey] = protocol(descr, name, version)
                    else:
                        protocols[pkey].add_version(descr, name, version)
                    if is_latest:
                        latest_ver_protos += 1
                else:	# We're assuming 'F'
                    if len(parts) < 5:
                        print 'Error in %s:%d: %s' % (filename, line_num, line)
                        return 1
                    descr = parts[1]
                    name = parts[2]
                    fkey = name.lower()
                    dtype = parts[3]
                    pkey = parts[4].lower()
                    protocols[pkey].add_field(fkey, descr, name, dtype, version)
                    if is_latest:
                        latest_ver_fields += 1

    tmpl_data['num_protocols'] = len(protocols)
    for pk in protocols.keys():
        tmpl_data['num_fields'] += len(protocols[pk].fields)

    # Write out our data
    initial = ''
    pkeys = protocols.keys()
    pkeys.sort()
    tmpl_data['approx_fields'] = (latest_ver_fields / 1000) * 1000
    tmpl_data['approx_protos'] = (latest_ver_protos / 100) * 100

    locale.setlocale(locale.LC_NUMERIC, 'en_US.UTF-8')
    index_f = open('index.wml', 'w')
    index_f.write(pagetemplate.index_header_begin % tmpl_data)

    for pk in pkeys:
        if initial != pk[0]:
            initial = pk[0]
            tmpl_data['proto_initial'] = initial
            tmpl_data['proto_uinitial'] = initial.upper()
            index_f.write(pagetemplate.section_link % tmpl_data)
    index_f.write(pagetemplate.index_header_end)

    make_f.write('\n\nDFILTER_PAGES = ')

    initial = ''

    for pk in pkeys:
        if initial != pk[0]:
            if initial != '':
                index_f.write(pagetemplate.index_section_end)
            initial = pk[0]
            index_f.write(pagetemplate.index_section_begin %
                protocols[pk].get_values())
        if protocols[pk].has_fields():
            index_f.write(pagetemplate.index_entry % protocols[pk].get_values())
        else:
            index_f.write(pagetemplate.index_nolink_entry % protocols[pk].get_values())

        if not protocols[pk].has_fields():
            continue

        make_f.write('\\\n\t' + protocols[pk].path() + '\t')

        proto_f = open(protocols[pk].path('wml'), 'w')
        proto_f.write(pagetemplate.proto_page_header %
            protocols[pk].get_values())

        fkeys = protocols[pk].fields.keys()
        fkeys.sort()
        if len(fkeys) > 0:
            proto_f.write(pagetemplate.field_section_begin)
            for fk in fkeys:
                proto_f.write(pagetemplate.field_section_entry %
                    protocols[pk].get_values(fk))
            proto_f.write(pagetemplate.field_section_end)

        proto_f.write(pagetemplate.proto_page_footer)
        proto_f.close()

    index_f.write(pagetemplate.index_section_end + pagetemplate.index_page_footer)
    index_f.close()

    make_f.write('\n')
    make_f.close()

#
# On with the show
#
if __name__ == '__main__':
    profile = 0
    if profile:
        profile.run('main()')
    else:
        sys.exit(main())
