#!/bin/bash

cd /Users/gerald/Development/wswebdev/security/_src

for wfil in /Users/gerald/Development/wsweb/security/wnpa-sec-*.wml ; do
    yfil=`basename $wfil .wml`.yml
    cp $wfil $yfil
done

# - wireshark:docid
# - wireshark:endver
# - wireshark:filedate
# - wireshark:fixver
# x wireshark:left-column
# x wireshark:page-footer
# x wireshark:right-column-end
# x wireshark:right-column-start
# - wireshark:startver
# x wireshark:top-navbar

sed -i .bak -e 's,^<define-tag wireshark:filedate>,file_date: ,' wnpa-sec-*.yml

sed -i .bak -e 's,^<define-tag wireshark:fixver>,fixed_versions: ,' wnpa-sec-*.yml
sed -i .bak -e 's,<wireshark:fixver />,{{ fixed_versions }},' wnpa-sec-*.yml

sed -i .bak -e 's,^<define-tag wireshark:startver>,start_version: ,' wnpa-sec-*.yml
sed -i .bak -e 's,<wireshark:startver />,{{ start_version }},' wnpa-sec-*.yml

sed -i .bak -e 's,^<define-tag wireshark:endver>,end_version: ,' wnpa-sec-*.yml
sed -i .bak -e 's,<wireshark:endver />,{{ end_version }},' wnpa-sec-*.yml

sed -i .bak -e 's,<wireshark:docid />,{{ document_id }},' wnpa-sec-*.yml
sed -i .bak -e 's,<wireshark:filedate />,{{ file_date }},' wnpa-sec-*.yml

sed -i .bak -e 's,<super>&#174;</super>,,g' wnpa-sec-*.yml

sed -i .bak -e 's,</define-tag>$,,' wnpa-sec-*.yml

for fil in wnpa-sec-*.yml ; do
    echo "Converting $fil"
    grep -v '^#include "pageparts.wml"' $fil > $fil.bak1
    grep -v '^<define-tag wireshark:docid>' $fil.bak1 > $fil.bak2
    grep -v '^<set-var fileinfo=<get-file-properties <__file__>>>' $fil.bak2 > $fil.bak3
    grep -v '^<wireshark:page-' $fil.bak3 > $fil.bak4
    grep -v '^<wireshark:top-navbar>' $fil.bak4 > $fil.bak5
    grep -v '^<wireshark:left-column>' $fil.bak5 > $fil.bak6
    grep -v '^<wireshark:right-column-' $fil.bak6 > $fil.bak7
    grep -v '^<b>Date:</b> ' $fil.bak7 > $fil.bak8
    grep -v '^<b>Docid:</b> ' $fil.bak8 > $fil.bak9
    grep -v '^<b>Fixed in:</b> ' $fil.bak9 > $fil.bak10

    awk '
    BEGIN { in_summary = 0; in_v = 0; in_details = 0 }
    /^<h1>Summary<\/h1>/ { in_summary = 1; next; }
    /^<h2>Description<\/h2>/ { next; }
    /^<h1>Details<\/h1>/ {
        in_summary = 0;
        in_details = 1;
        printf ("body: |\n");
        next;
    }
    in_summary == 0 && in_p == 0 && in_details == 0 { print }

    in_summary && /^<\/p>/ { in_v = 0 ; printf ("\n"); }
    in_summary && in_v { printf("    %s\n", $0); }
    in_summary && /^<b>/ {
        in_v = 1;
        name_f = $1;
        val_f = 2;
        if (match($2, /<\/b>/) > 0) {
            name_f = $1 " " $2;
            val_f = 3;
        }
        printf("\n%s |\n   ", name_f);
        for (i = val_f; i <= NF; i++) {
            printf(" %s", $i);
        }
        printf("\n");
    }
    in_details { print "    " $0; }
    ' < $fil.bak10 > $fil.bak11

    cat -s $fil.bak11 > $fil

    sed -i .bak '/^body: |/,/^    <p>/ {/^    $/ d;}' $fil
    sed -i .bak '/./,/^$/!d' $fil
done

sed -i .bak -e 's,^<b>Name:</b>,name:,' wnpa-sec-*.yml
sed -i .bak -e 's,^<b>Versions affected:</b>,affected_versions:,' wnpa-sec-*.yml
sed -i .bak -e 's,^<b>Related:</b>,related:,' wnpa-sec-*.yml
sed -i .bak -e 's,^<b>References:</b>,references:,' wnpa-sec-*.yml

sed -i .bak '/^name:/,/^[a-z]/ s, version.*,,' *.yml
sed -i .bak '/^name:/,/^[a-z]/ {/^    {{ / d;}' *.yml

sed -i .bak -e 's,class="item_list",class="item-list",' wnpa-sec-*.yml
sed -i .bak -e 's,<i>,<em>,' wnpa-sec-*.yml
sed -i .bak -e 's,</i>,</em>,' wnpa-sec-*.yml
sed -i .bak -e 's,<b>,<strong>,' wnpa-sec-*.yml
sed -i .bak -e 's,</b>,</strong>,' wnpa-sec-*.yml
