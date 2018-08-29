#!/bin/bash
#
# $Id$

BINDIR=`dirname $0`
ROOTDIR="$BINDIR/.."
WSDEVDIR=~/Development/wireshark

$WSDEVDIR/help/faq.py -b > $ROOTDIR/_templates/faq_contents.html

$BINDIR/get-version-info.py || exit 1
$BINDIR/create-relnote-list.py || exit 1
$BINDIR/get-authors.py || exit 1
$BINDIR/gen-js-oui.py || exit 1
$BINDIR/get-blog-entries.py > $ROOTDIR/_templates/blog-entries.html

$BINDIR/create-advisories.py || exit 1
git add $ROOTDIR/security/wnpa-sec-[0-9][0-9][0-9][0-9]-[0-9][0-9]*.html 2> /dev/null

$BINDIR/create-news.py || exit 1
git add $ROOTDIR/news/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.html 2> /dev/null
# svn propset svn:keywords Id $ROOTDIR/news/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.html > /dev/null 2>&1
git add $ROOTDIR/news/_src/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.yml 2> /dev/null
# svn propset svn:keywords Id $ROOTDIR/news/_src/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.yml > /dev/null 2>&1
git add $ROOTDIR/_templates/news_list.html

