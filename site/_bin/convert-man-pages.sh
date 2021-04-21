#!/bin/sh
#
# Convert-man-pages - convert

BASEDIR=`dirname $0`
WSDIR=`pwd`
UPDATEDIR="$BASEDIR/../docs/man-pages"
BUILD_CMD=ninja

if [ ! -f build.ninja ] ; then
    BUILD_CMD=make
fi

$BUILD_CMD docs || exit 1
cd doc || exit 1

if [ ! -s wireshark.1 -o ! -s wireshark.html -o ! -s tshark.1 -o ! -s tshark.html ] ; then
    echo "Can't find {wireshark,tshark}.{1,html} (or one of them is empty)"
    exit 1
fi

ls *.html | grep -v 2deb.html | \
while read MANPAGE ; do
    echo "Converting $MANPAGE → $UPDATEDIR/$MANPAGE"
    sed \
        -e 's:href=".*ws.css":href="/assets/css/ws.css":' \
        -e '/link rev="made" href="mailto:/d' \
        < $MANPAGE > $UPDATEDIR/$MANPAGE
done

echo "Running create-man-page-list"
$BASEDIR/create-man-page-list.py
