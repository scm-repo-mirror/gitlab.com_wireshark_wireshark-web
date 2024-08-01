#!/bin/bash
#

set -e -u -o pipefail

BINDIR=$( dirname "$0" )
ASTRO_SITE_DIR="$BINDIR/../src"

if FAQ_HTML="$( curl --fail --location https://www.wireshark.org/download/automated/.release/faq.html.gz 2> /dev/null | gzip -d )" && [ -n "$FAQ_HTML" ] ; then
    printf "%s" "$FAQ_HTML" | xmllint \
        --html \
        --format \
        --xpath '//body/*' \
        - \
        > "$ASTRO_SITE_DIR/components/FAQContents/FAQContents.html"
    printf "Updated FAQ\\n"
else
    printf "Failed to update FAQ\\n"
fi

"$BINDIR/get-version-info.py"
"$BINDIR/create-relnote-list.py"
"$BINDIR/get-authors.py"
"$BINDIR/gen-js-oui.py"
"$BINDIR/gen-appcasts.py"

"$BINDIR/create-advisories.py"
git add "$ASTRO_SITE_DIR/pages/security/wnpa-sec-[0-9][0-9][0-9][0-9]-[0-9][0-9]*.astro" 2> /dev/null

"$BINDIR/create-news.py"
git add "$ASTRO_SITE_DIR/src/pages/news/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.astro" 2> /dev/null
git add "$ASTRO_SITE_DIR/src/pages/news/default.astro" 2> /dev/null
git add "$ASTRO_SITE_DIR/_templates/news_list.html"

curl --fail --location \
    --output "$ASTRO_SITE_DIR/../public/css/ws.css" \
    https://gitlab.com/wireshark/wireshark/-/raw/master/doc/ws.css
git add "$ASTRO_SITE_DIR/../public/css/ws.css"
