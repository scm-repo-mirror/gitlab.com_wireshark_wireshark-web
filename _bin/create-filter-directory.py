#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# Imports
#

import glob
import re
import os
import os.path
import locale
import sys
import profile
import itertools
import yaml
from subprocess import call

#
# Global variables
#

version_re = re.compile(r'_db/dfilter-list-(\d+\.\d+\.\d+[^.]*)\.txt')

all_versions = []
version_enum = {}
protocols = {}
tmpl_data = {}
version_cache = {}

#
# Templates
#

proto_index_fields = '''\
      {
        'description': '%(protocol_description)s',
        'name': '%(protocol_name)s',
        'count': %(field_count)s,
        'versions': '%(protocol_versions)s',
      },
'''

proto_index_defs = '''\
{%% set num_protocols = %(num_protocols)s %%}
{%% set num_fields = %(num_fields)s %%}
{%% set latest_version = '%(latest_version)s' %%}
'''

proto_page_defs = '''\
"protocol_name": "%(protocol_name)s",
"protocol_description": "%(protocol_description)s",
"protocol_versions": "%(protocol_versions)s",
"protocol_fields": [
'''

proto_page_fields = '''\
  {
    "name": "%(field_name)s",
    "data_type": "%(field_data_type)s",
    "description": "%(field_descr)s",
    "versions": "%(field_versions)s"
  }
'''


#
# Functions
#

# http://www.codinghorror.com/blog/2007/12/sorting-for-humans-natural-sort-order.html
def sort_nicely( l ):
    """ Sort the given list in the way that humans expect.
    """
    convert = lambda text: int(text) if text.isdigit() else text
    alphanum_key = lambda key: [ convert(c) for c in re.split('([0-9]+)', key) ]
    l.sort( key=alphanum_key )

# http://stackoverflow.com/questions/4628333/converting-a-list-of-integers-into-range-in-python
def ranges(i):
    for a, b in itertools.groupby(enumerate(i), lambda x_y: x_y[1] - x_y[0]):
        b = list(b)
        yield b[0][1], b[-1][1]

def version_span(version_list):
    '''
    Given a sorted list of version strings, compare it to the global
    "all_versions" list and collapse any consecutive runs.

    Arguments:
      version_list: sorted list of version strings

    Returns:
      Collapsed version string, e.g. "0.9.1 to 0.9.12, 0.10.0 to 0.10.2"
    '''

    # Attach numbers to our versions so groupby can tell if they're consecutive
    ver_seq = list( (version_enum[v]) for v in version_list if v in version_enum )

    span_list = []
    for span in list(ranges(ver_seq)):
        if (span[0] == span[1]):
            span_list.append(all_versions[span[0]])
        else:
            span_list.append(all_versions[span[0]] + ' to ' + all_versions[span[1]])

    return ', '.join(span_list)


def data_type_descr(dtype):
    '''
    Given a data type, return its name
    '''
    # tshark -G ftypes | sort | sed -e "s/^/        '/" -e "s/    /':     '/" -e "s/$/',/"
    data_types = {
        'FT_ABSOLUTE_TIME':	'Date and time',
        'FT_AX25':	'AX.25 address',
        'FT_BOOLEAN':	'Boolean',
        'FT_BYTES':	'Sequence of bytes',
        'FT_CHAR':	'Character, 1 byte',
        'FT_DOUBLE':	'Floating point (double-precision)',
        'FT_ETHER':	'Ethernet or other MAC address',
        'FT_EUI64':	'EUI64 address',
        'FT_FCWWN':	'Fibre Channel WWN',
        'FT_FLOAT':	'Floating point (single-precision)',
        'FT_FRAMENUM':	'Frame number',
        'FT_GUID':	'Globally Unique Identifier',
        'FT_IEEE_11073_FLOAT':	'IEEE-11073 Floating point (32-bit)',
        'FT_IEEE_11073_SFLOAT':	'IEEE-11073 Floating point (16-bit)',
        'FT_INT16':	'Signed integer, 2 bytes',
        'FT_INT24':	'Signed integer, 3 bytes',
        'FT_INT32':	'Signed integer, 4 bytes',
        'FT_INT40':	'Signed integer, 5 bytes',
        'FT_INT48':	'Signed integer, 6 bytes',
        'FT_INT56':	'Signed integer, 7 bytes',
        'FT_INT64':	'Signed integer, 8 bytes',
        'FT_INT8':	'Signed integer, 1 byte',
        'FT_IPXNET':	'IPX network number',
        'FT_IPv4':	'IPv4 address',
        'FT_IPv6':	'IPv6 address',
        'FT_NONE':	'Label',
        'FT_OID':	'ASN.1 object identifier',
        'FT_PCRE':	'Compiled Perl-Compatible Regular Expression (GRegex) object',
        'FT_PROTOCOL':	'Protocol',
        'FT_RELATIVE_TIME':	'Time offset',
        'FT_REL_OID':	'ASN.1 relative object identifier',
        'FT_STRING':	'Character string',
        'FT_STRINGZ':	'Character string',
        'FT_STRINGZPAD':	'Character string',
        'FT_SYSTEM_ID':	'OSI System-ID',
        'FT_UINT16':	'Unsigned integer, 2 bytes',
        'FT_UINT24':	'Unsigned integer, 3 bytes',
        'FT_UINT32':	'Unsigned integer, 4 bytes',
        'FT_UINT40':	'Unsigned integer, 5 bytes',
        'FT_UINT48':	'Unsigned integer, 6 bytes',
        'FT_UINT56':	'Unsigned integer, 7 bytes',
        'FT_UINT64':	'Unsigned integer, 8 bytes',
        'FT_UINT8':	'Unsigned integer, 1 byte',
        'FT_UINT_BYTES':	'Sequence of bytes',
        'FT_UINT_STRING':	'Character string',
        'FT_VINES':	'VINES address',

        # 1.[02] only
        'GUID': 'Globally Unique Identifier',
        'OID':  'ASN.1 object identifier',

        # 1.[246] only
        'FT_EBCDIC':    'EBCDIC character string',

    }
    if dtype in data_types:
        return data_types[dtype]
    else:
        sys.stderr.write('Unknown field type ' + dtype + '\n')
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
        if version != self.versions[-1]:
            self.versions.append(version)
            self.descr = descr
            self.name = name

    def add_field(self, fkey, descr, name, dtype, version):
        if fkey not in self.fields:
            self.fields[fkey] = field(descr, name, dtype, version)
        else:
            self.fields[fkey].add_field(descr, name, dtype, version)

    def path(self, ext = 'html'):
        return os.path.join('_src', self.name[0].lower(), self.name.lower() + '.' + ext)

    def get_values(self, field=None):
        vals = {}
        if field is None:
            vals['protocol_description'] = self.descr.replace("'", r"\'")
            #vals['proto_linitial'] = self.name[0].lower()
            #vals['proto_uinitial'] = self.name[0].upper()
            vals['protocol_name'] = self.name
            vals['protocol_versions'] = version_span(self.versions)
            #vals['relative_path'] = self.path()
            vals['field_count'] = len(self.fields)
            #if len(self.fields) == 1:
            #    vals['plurality'] = ''
            #else:
            #    vals['plurality'] = 's'
        else:
            vals['field_descr'] = self.fields[field].descr.replace("'", r"\'")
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
        if version != self.versions[-1]:
            self.versions.append(version)
            self.descr = descr
            self.name = name
            self.dt_descr = data_type_descr(dtype)

#
# Main program
#

def main():
    dfref_path = os.path.join(os.path.dirname(__file__), '..', 'docs', 'dfref')
    this_path = os.path.join('_bin', os.path.basename(__file__))
    os.chdir(dfref_path)

    tmpl_data['num_protocols'] = 0
    tmpl_data['num_fields'] = 0
    tmpl_data['latest_version'] = '0.0.0'
    latest_ver_fields = 0
    latest_ver_protos = 0

    #make_f = open('Makefile.dfilter', 'w')
    #make_f.write('\nDFILTER_LISTS =')

    # Parse through each display filter list
    df_files = glob.glob('_db/dfilter-list-*.txt')
    sort_nicely(df_files)

    for filename in df_files:
        #make_f.write('\\\n\t' + filename + '\t')
        res = version_re.match(filename)
        if res is not None:
            version = res.group(1)

            all_versions.append(version)
            print('Added version ' + version)

            tmpl_data['latest_version'] = version
            latest_ver_fields = 0
            latest_ver_protos = 0
            line_num = 0

            with open(filename, mode='r', encoding='utf-8') as dump_f:
                for line in dump_f.readlines():
                    line_num += 1
                    line = line.strip()
                    parts = line.split('\t')
                    if parts[0] == 'P':
                        descr = parts[1]
                        name = parts[2]
                        pkey = parts[2].lower()
                        if pkey not in protocols:
                            protocols[pkey] = protocol(descr, name, version)
                        else:
                            protocols[pkey].add_version(descr, name, version)
                        latest_ver_protos += 1
                    else:	# We're assuming 'F'
                        if len(parts) < 5:
                            print('Error in %s:%d: %s' % (filename, line_num, line))
                            return 1
                        descr = parts[1]
                        name = parts[2]
                        fkey = name.lower()
                        dtype = parts[3]
                        pkey = parts[4].lower()
                        protocols[pkey].add_field(fkey, descr, name, dtype, version)
                        latest_ver_fields += 1

    tmpl_data['num_protocols'] = len(protocols)
    for pk in list(protocols.keys()):
        tmpl_data['num_fields'] += len(protocols[pk].fields)

    version_enum.update( (v, k) for k, v in enumerate(all_versions) )

    # Write out our data
    initial = ''
    pkeys = list(protocols.keys())
    pkeys.sort()
    tmpl_data['approx_fields'] = (latest_ver_fields / 1000) * 1000
    tmpl_data['approx_protos'] = (latest_ver_protos / 100) * 100

    locale.setlocale(locale.LC_NUMERIC, 'en_US.UTF-8')
    proto_list_path = os.path.join('..', '..', '_templates', 'proto_list.html')
    proto_list_f = open(proto_list_path, mode='w', encoding='utf-8')
    proto_list_f.write('{# DO NOT EDIT. Generated by ' + this_path + ' #}\n')
    proto_list_f.write('{% set protocol_sections = [\n')

    #make_f.write('\n\nDFILTER_PAGES = ')

    initial = ''

    for pk in pkeys:
        if initial != pk[0]:
            if initial != '':
                proto_list_f.write('    ],\n')
                proto_list_f.write('  },\n')
            initial = pk[0].lower()
            proto_list_f.write("  {\n")
            proto_list_f.write("    'name': '" + initial + "',\n")
            proto_list_f.write("    'fields': [\n")

        if not protocols[pk].has_fields():
            continue

        #make_f.write('\\\n\t' + protocols[pk].path() + '\t')

        proto_list_f.write(proto_index_fields % protocols[pk].get_values())

        proto_dict = {
            '_comment': '# DO NOT EDIT. Generated by ' + this_path,
            'protocol_fields': []
        }
        proto_dict.update(protocols[pk].get_values())


        fkeys = list(protocols[pk].fields.keys())
        fkeys.sort()
        if len(fkeys) > 0:
            for fk in fkeys:
                proto_dict['protocol_fields'].append(protocols[pk].get_values(fk))

                #proto_f.write(proto_page_fields % protocols[pk].get_values(fk))

        proto_f = open(protocols[pk].path('yml'), mode='w', encoding='utf-8')
        yaml.safe_dump(proto_dict, proto_f, indent=2, allow_unicode=True)
        proto_f.close()

    proto_list_f.write('    ]\n')
    proto_list_f.write('  }\n')
    proto_list_f.write('] %}\n')
    proto_list_f.write(proto_index_defs % tmpl_data)
    proto_list_f.close()

    #make_f.write('\n')
    #make_f.close()

    add_cmd = ['git', 'add', proto_list_path]
    add_cmd.extend(glob.glob('_db/dfilter-list-*.txt'))
    add_cmd.extend(glob.glob('_src/?/*.yml'))
    call(add_cmd)

#
# On with the show
#
if __name__ == '__main__':
    profile = 0
    if profile:
        profile.run('main()')
    else:
        sys.exit(main())
