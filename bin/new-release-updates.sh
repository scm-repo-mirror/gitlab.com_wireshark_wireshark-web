#!/bin/bash
#

set -e

BINDIR=$( dirname "$0" )
SITEDIR="$BINDIR/../site"
WSDEVDIR=~/Development/wireshark

if [ -d "$WSDEVDIR/build" ] ;then
    pushd .
    cd "$WSDEVDIR/build"
    ninja faq_html
    popd
    xmllint \
        --html \
        --format \
        --xpath '//body/*' \
        "$WSDEVDIR/build/docbook/faq.html" \
        > "$SITEDIR/src/components/FAQContents/FAQContents.html"
    cp "$SITEDIR/src/components/FAQContents/FAQContents.html" "$SITEDIR/_templates/faq_contents.html"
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
