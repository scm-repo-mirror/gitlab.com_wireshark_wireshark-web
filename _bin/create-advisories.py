#!/bin/bash
#
# List-advisories - Create an include-able list of security advisories.
# We'll have to make this smarter at some point.

function exit_err
{
    if [ -n "$*" ] ; then
        echo "$*"
    fi
    exit 1
}

ADVISORIES=`ls wnpa-sec-*.wml | \
        sed -e 's/.wml//' | \
        sort -r -n`

for ADV in $ADVISORIES ; do
    NAME=`grep '^<b>Name:</b> ' $ADV.wml | sed -e 's,^<b>Name:</b> ,,g' -e 's/ in.*version.*//'`
    if [ -z "$NAME" ] ; then exit_err "$ADV missing or invalid Name" ; fi

    FIXVER=`grep '^<define-tag wireshark:fixver>' $ADV.wml | sed -e 's,<[^0-9]*>,,g'`
    if [ -z "$FIXVER" ] ; then exit_err "$ADV missing or invalid wireshark:fixver" ; fi

    cat <<Fin
    <li><href url="$ADV.html" name="$ADV">: $NAME, fixed in $FIXVER
    </li>

Fin

done
