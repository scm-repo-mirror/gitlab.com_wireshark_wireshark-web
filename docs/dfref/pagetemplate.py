# Display filter directory page templates
# $Id: pagetemplate.py,v 1.6 2005/03/29 22:51:29 gerald Exp $

# Index page:
#
# index_header_begin
# section_link [ section_link [ section_link ] ... ]
# index_header_end
# index_section_begin
# index_entry [ index_entry [ index_entry ] ... ]
# index_section_end
# [ more index sections ... ]
# index_page_footer

index_header_begin = '''\
#include "pageparts.wml"
# $Id: pagetemplate.py,v 1.6 2005/03/29 22:51:29 gerald Exp $

<wireshark:page-header page-title="Display Filter Reference: Index">
<wireshark:top-navbar>

<wireshark:ad728x90>

<wireshark:left-menu>

  <!-- RIGHT COLUMN -->
  <div id="right">

<div class="s_block">

<h1>Display Filter Reference</h1>

<p>
Wireshark's most powerful feature is its vast array of display filters
(over %(approx_fields)s as of version  %(latest_version)s).  They let you drill
drill down to the exact traffic you want to see and are the basis of many
of Wireshark's other features, such as the coloring rules.
</p>

<p>
This is a reference.  If you need help using display filters, please see
the <href name="wireshark-filter" url="../man-pages/wireshark-filter.html">
and the <href name="User's Guide" url="../">.
</p>

<h2>Index</h2>
'''

section_link = '<a href="#section_%(proto_initial)s">%(proto_uinitial)s</a>\n'

index_header_end = '''\
'''

index_section_begin = '''
<a name="section_%(proto_linitial)s"></a>
<h1>%(proto_uinitial)s</h1>
'''

index_entry = '''
<div style="text-indent: 12px;">
  %(proto_name)s: <a href="%(relative_path)s">%(proto_descr)s</a>
  (%(proto_versions)s, %(num_fields)s field%(plurality)s)
</div>
'''

index_section_end = '''
'''

index_page_footer = '''
</div>

</div>
  <!-- RIGHT COLUMN ENDS -->

<wireshark:page-footer>
'''

# Protocol page:
#
# proto_page_header
# field_section_begin
# field_section_entry
# [ more field table entries ... ]
# field_section_end
# proto_page_footer

proto_page_header = '''\
#include "pageparts.wml"
# $Id: pagetemplate.py,v 1.6 2005/03/29 22:51:29 gerald Exp $

<wireshark:page-header page-title="Display Filter Reference: %(proto_descr)s">
<wireshark:top-navbar>

<wireshark:ad728x90>

<wireshark:left-menu>

  <!-- RIGHT COLUMN -->
  <div id="right">

<div class="s_block">

<h1>Display Filter Reference: %(proto_descr)s</h1>

<div><b>Protocol field name:</b> %(proto_name)s</div>
<div><b>Versions:</b> %(proto_versions)s</div>

<p>
<href name="Back to Display Filter Reference" url="../">
</p>
'''

field_section_begin = '''
<div style="margin-top: 15px;">
<table cellspacing=1 cellpadding=2 border=0>
<tr style="background-color: #14698e; color: #ffffff;">
  <th>Field name</th>
  <th>Type</th>
  <th>Description</th>
  <th>Versions</th>
</tr>
'''

field_section_entry = '''
<tr>
  <td>%(field_name)s</td>
  <td>%(field_data_type)s</td>
  <td>%(field_descr)s</td>
  <td>%(field_versions)s</td>
</tr>
'''

field_section_end = '''
</table>
</div>
'''
proto_page_footer = '''
</div>

</div>
  <!-- RIGHT COLUMN ENDS -->

<wireshark:page-footer>
'''
