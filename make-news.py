#!/usr/bin/env python

import os
import os.path
import re

months = {
    '01': 'Jan', '02': 'Feb', '03': 'Mar', '04': 'Apr',
    '05': 'May', '06': 'Jun', '07': 'Jul', '08': 'Aug',
    '09': 'Sep', '10': 'Oct', '11': 'Nov', '12': 'Dec'
    }

art_re = re.compile(r'([12][90]\d\d)(\d\d)(\d\d)[a-z].py')

def main():
    articles = os.listdir('news')
    for article in articles:
        m = art_re.match(article)
        if m:
            year = m.group(1)
            month = months[m.group(2)]
            day = int (m.group(3))

            print 'article: %s %d, %s' % (month, day, year)
            parts = {}
            execfile(os.path.join('news', article), parts)
            print 'title: ' + parts['title']

if __name__ == '__main__':
    main()
