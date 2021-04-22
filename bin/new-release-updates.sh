#!/bin/bash
#

set -e

BINDIR=$( dirname "$0" )
SITEDIR="$BINDIR/../site"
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
        > "$SITEDIR/_templates/faq_contents.html"
fi

"$BINDIR/get-version-info.py"
"$BINDIR/create-relnote-list.py"
"$BINDIR/get-authors.py"
"$BINDIR/gen-js-oui.py"
"$BINDIR/get-blog-entries.py" > "$SITEDIR/_templates/blog-entries.html"

"$BINDIR/create-advisories.py"
git add "$SITEDIR/security/wnpa-sec-[0-9][0-9][0-9][0-9]-[0-9][0-9]*.html" 2> /dev/null

"$BINDIR/create-news.py"
git add "$SITEDIR/news/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.html" 2> /dev/null
git add "$SITEDIR/news/_src/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.yml" 2> /dev/null
git add "$SITEDIR/_templates/news_list.html"

cp "$WSDEVDIR/docbook/ws.css" "$SITEDIR/_assets/css/ws.css"
git add "$SITEDIR/_assets/css/ws.css"
