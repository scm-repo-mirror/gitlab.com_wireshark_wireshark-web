#!/bin/bash
#
# Convert-man-pages - convert

set -e

BASEDIR=$(dirname "$0")
UPDATEDIR="$BASEDIR/../site/docs/man-pages"
TOP_LEVEL=$( git rev-parse --show-toplevel )

cd "${TOP_LEVEL}/build" || exit 1

ninja docs || cmake --build . --target docs
cd doc

if [[ ! -s wireshark.1 ]] || [[ ! -s wireshark.html ]] || [[ ! -s tshark.1 ]] || [[ ! -s tshark.html ]] ; then
    echo "Can't find {wireshark,tshark}.{1,html} (or one of them is empty)"
    exit 1
fi

ls *.html | grep -v 2deb.html | \
while read -r MANPAGE ; do
    echo "Converting $MANPAGE → $UPDATEDIR/$MANPAGE"
    sed \
        -e 's:href=".*ws.css":href="/assets/css/ws.css":' \
        -e '/link rev="made" href="mailto:/d' \
        < "$MANPAGE" > "$UPDATEDIR/$MANPAGE"
done

echo "Running create-man-page-list"
"$BASEDIR/create-man-page-list.py"
