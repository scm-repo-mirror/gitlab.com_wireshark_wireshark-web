#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# $Id: create-filter-directory.py,v 1.3 2005/03/29 22:51:29 gerald Exp $

#
# Imports
#

import codecs
import os.path
import sys
import json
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
    tmpl_data = tmpl_f.read()
    tmpl_data.encode('utf-8')
    tmpl_f.close()

    proto_f = codecs.open(field_file, mode='r', encoding='utf-8')
    proto_dict = json.load(proto_f)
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
        sys.exit('Usage: ' + this_path + ' [json data file] [template file]' )
    profile = 0
    if profile:
        profile.run('main(sys.argv[1], sys.argv[2])')
    else:
        sys.exit(main(sys.argv[1], sys.argv[2]))
