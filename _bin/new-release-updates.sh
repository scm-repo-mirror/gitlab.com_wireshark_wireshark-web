#!/bin/bash
#

set -e

BINDIR=$( dirname "$0" )
ROOTDIR="$BINDIR/.."
WSDEVDIR=~/Development/wireshark

if [ -d "$WSDEVDIR/cmbuild" ] ;then
    pushd .
    cd "$WSDEVDIR/cmbuild"
    ninja faq_html
    popd
    xmllint \
        --html \
        --format \
        --xpath '//body/*' \
        "$WSDEVDIR/cmbuild/docbook/faq.html" \
        > "$ROOTDIR/_templates/faq_contents.html"
fi

$BINDIR/get-version-info.py
$BINDIR/create-relnote-list.py
$BINDIR/get-authors.py
$BINDIR/gen-js-oui.py
$BINDIR/get-blog-entries.py > $ROOTDIR/_templates/blog-entries.html

$BINDIR/create-advisories.py
git add $ROOTDIR/security/wnpa-sec-[0-9][0-9][0-9][0-9]-[0-9][0-9]*.html 2> /dev/null

$BINDIR/create-news.py
git add $ROOTDIR/news/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.html 2> /dev/null
# svn propset svn:keywords Id $ROOTDIR/news/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.html > /dev/null 2>&1
git add $ROOTDIR/news/_src/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.yml 2> /dev/null
# svn propset svn:keywords Id $ROOTDIR/news/_src/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.yml > /dev/null 2>&1
git add $ROOTDIR/_templates/news_list.html

cp "$WSDEVDIR/docbook/ws.css" "$ROOTDIR/_assets/css/ws.css"
git add "$ROOTDIR/_assets/css/ws.css"