#!/usr/bin/env python
# -*- coding: utf-8 -*- #

AUTHOR = u'Gerald Combs'
SITENAME = u'Wireshark'
SITEURL = ''
THEME = u'bootstrap'

TIMEZONE = 'US/Pacific'

DEFAULT_LANG = u'en'

OUTPUT_PATH = '/web/dev.wireshark.org/docroot/'

# Blogroll
LINKS =  (('Pelican', 'http://docs.notmyidea.org/alexis/pelican/'),
          ('Python.org', 'http://python.org'),
          ('Jinja2', 'http://jinja.pocoo.org'),
          ('You can modify those links in your config file', '#'),)

# Social widget
SOCIAL = (('You can add links in your config file', '#'),
          ('Another social link', '#'),)

GOOGLE_ANALYTICS = u'UA-605389-2'

DEFAULT_PAGINATION = False

PAGE_DIR = ''
ARTICLE_DIR = 'news'

TEMPLATE_PAGES = {
	'content/index.html': 'output/index.html',
}

DIRECT_TEMPLATES = ''
PAGINATED_DIRECT_TEMPLATES = ''

INDEX_SAVE_AS = 'news/index.html'
PAGE_SAVE_AS = 'news/{slug}.html'
PAGE_URL = 'news/{slug}.html'