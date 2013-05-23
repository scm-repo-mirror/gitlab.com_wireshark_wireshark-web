#!/bin/bash
#
# $Id$

BINDIR=`dirname $0`
ROOTDIR="$BINDIR/.."

$BINDIR/get-version-info.py

$BINDIR/create-news.py
svn add $ROOTDIR/news/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.html 2> /dev/null
svn propset svn:keywords Id $ROOTDIR/news/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.html > /dev/null 2>&1
svn add $ROOTDIR/news/_src/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.yml 2> /dev/null
svn propset svn:keywords Id $ROOTDIR/news/_src/[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]*.yml > /dev/null 2>&1

