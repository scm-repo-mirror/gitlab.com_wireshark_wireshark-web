#!/bin/bash

set -e

if ! type -p yq > /dev/null 2>&1 ;then
    echo "yq command not found"
fi

ADVISORIES=$@

if [ -z "$ADVISORIES" ] ; then
    ADVISORIES=$( ls wnpa-sec-"$( date +%Y)"-??.yml )
fi

for ADVISORY in $ADVISORIES ; do
    printf "https://www.wireshark.org/security/%s.html\\n" "$( basename "$ADVISORY" .yml )"
    BUG_ID=$( grep ^bug_ids "$ADVISORY" | sed -e "s/^bug_ids.*\['//" -e "s/'\]//" )
    if [ -n "$BUG_ID" ] ; then
        printf "https://bugs.wireshark.org/bugzilla/show_bug.cgi?id=%d\\n" "$BUG_ID"
    fi

    printf "\\n"
done