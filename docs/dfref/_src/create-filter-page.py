#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Create individual display filter pages. Here be lesser dragons.
# Mynt would take a long time to render these itself so we only use it to
# create a single template page (/templates/filter-page-template.html) and
# use it + this script to generate individual filter pages.
#
# $Id: create-filter-directory.py,v 1.3 2005/03/29 22:51:29 gerald Exp $

#
# Imports
#

import codecs
import os.path
import sys
import yaml
from string import Template

#
# Global variables
#

this_path = os.path.join('docs', 'dfref', '_src', os.path.basename(__file__))

#
# Main program
#

def main(field_file=None, tmpl_path=None):
    if field_file is None:
        sys.exit(1)
        
    if tmpl_path is None:
        tmpl_path = os.path.join(os.path.dirname(__file__), 'filter-page-template.html')
    tmpl_f = codecs.open(tmpl_path, mode='r', encoding='utf-8')
    tmpl_data = tmpl_f.read().encode('ascii', 'xmlcharrefreplace')
    #tmpl_data
    tmpl_f.close()

    proto_f = open(field_file, 'r')
    proto_dict = yaml.load(proto_f)
    proto_f.close()

    proto_dict['protocol_field_rows'] = ''
    for pf in proto_dict['protocol_fields']:
        proto_dict['protocol_field_rows'] += '''\
<tr>
  <td>%(field_name)s</td>
  <td>%(field_descr)s</td>
  <td>%(field_data_type)s</td>
  <td>%(field_versions)s</td>
</tr>
''' % pf

    print(Template(tmpl_data).safe_substitute(proto_dict))

#
# On with the show
#
if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('Usage: ' + this_path + ' [yaml data file] [template file]' )
    profile = 0
    if profile:
        profile.run('main(sys.argv[1], sys.argv[2])')
    else:
        sys.exit(main(sys.argv[1], sys.argv[2]))
