#!/bin/sh
#
# List-relnotes - Create an include-able list of release notes.
# We'll have to make this smarter at some point.

VERSIONS=`ls wireshark-*.wml | \
        sed -e 's/wireshark-//' -e 's/.wml//' | \
        sort -r -n -t . -k 1,1 -k 2,2 -k 3,3`

for VER in $VERSIONS ; do
    echo "      <li><href url=\"wireshark-$VER.html\" name=\"Wireshark $VER\">"
done
