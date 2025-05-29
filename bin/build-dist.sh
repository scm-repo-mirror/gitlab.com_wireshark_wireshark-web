#!/bin/bash
#
# build-dist - Build the main web site

set -e -u -o pipefail

TOP_LEVEL=$( git rev-parse --show-toplevel )
cd "$TOP_LEVEL/site"

printf "Working around https://github.com/withastro/astro/issues/6167\n"
while IFS= read -r idx_a ; do
    mv -v "$idx_a" "${idx_a/index.astro/default.astro}"
done < <(find src/pages -mindepth 2 -name index.astro)

npm run astro build

printf "Restoring source index files\n"
while IFS= read -r def_a ; do
    mv -v "$def_a" "${def_a/default.astro/index.astro}"
done < <(find src/pages -mindepth 2 -name default.astro)

cd ..

printf "Renaming and postprocessing dist index files\n"
while IFS= read -r def_f ; do
    # Rewrite the OpenGraph URLs to point to the _directory_
    # containing index.html .
    sed -e 's/\(<meta property="og:url" content="[^"]*\)default\.html">/\1">/g' \
        < "$def_f" > "${def_f/default.html/index.html}"
    rm "$def_f"
    printf "postprocessed '%s' -> '%s'\n" \
        "$def_f" "${def_f/default.html/index.html}"
done < <(find dist -name default.html)
