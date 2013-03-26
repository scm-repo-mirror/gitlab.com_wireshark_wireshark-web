#!/usr/bin/env python
'''\
get-blog-entries - Generates a Jinja2 macro listing recent blog entries.
'''

import feedparser
import time
import sys
import traceback

#sys.path.append('/web/staging.wireshark.org/wsweb/js/')
sys.path.append('/home/gerald/bin')


feed_url = 'https://blog.wireshark.org/feed/'

cat_img_map = {
    u'Announcement': 'announcement',
    u'Humor': 'entertainment',
    u'Info': 'info',
    u'Infrastructure': 'infrastructure',
    u'Analysis': 'investigate',
    u'Protocols': 'protocols',
    u'Tip': 'tip',
    u'Tools': 'tools',
    u'Video': 'video',
}

cat_img_default = 'default'
img_pfx_default = 'http://ws.cf.wireshark.net/image'

def main(minimize=True):
    content = '''\
{% macro list() %}
'''
    fdata = {}
    num_entries = 0
    try:
        feed = feedparser.parse(feed_url)
        num_entries = min(3, len(feed['entries']))
        entry_l = range(0, num_entries)


        for i in entry_l:
            cfld = feed['entries'][i]

            cfld['WS_cat_img'] = cat_img_default
            cfld['WS_img_pfx'] = img_pfx_default

            for tag in feed['entries'][i].tags:
                term = tag['term']
                if cat_img_map.has_key(term):
                    cfld['WS_cat_img'] = cat_img_map[term]
                    break

            cfld['WS_date'] = time.strftime("%b %e", cfld.updated_parsed)
            if i == entry_l[-1]:
                cfld['WS_last'] = ' last'
            else:
                cfld['WS_last'] = ''

            content += '''\
          <div class="record%(WS_last)s">
            <h2 class="title"><a href="%(link)s" title="%(title)s"><img src="%(WS_img_pfx)s/%(WS_cat_img)s.png" width="32" height="32" class="pull-right" alt=""/>%(title)s</a></h2>
            <p class="postinfo">%(WS_date)s &#124; By %(author)s</p>
          </div>
'''         % cfld

        cfld = feed['feed']
        if 'link' in feed:
            content += u'''\
              <p><a class="more" href="%(link)s" title="%(title)s&#8230;"><b>%(title)s Blog &raquo;</b></a></p>
    '''         % cfld

    except:
        traceback.print_exc()
        return 1

    content += '''\
{% endmacro %} ## list
'''
    sys.stdout.write(content.encode('utf-8'))
    return 0

if __name__ == "__main__":
    sys.exit(main())
