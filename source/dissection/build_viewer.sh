#!/bin/sh
# Bundle the dissection viewer (three.js r170 + loaders) into dissection/viewer.js.
# Needs three@0.170.0 and esbuild in NODE_MODULES (default /tmp/disb/node_modules).
set -e
NM=${NODE_MODULES:-/tmp/disb/node_modules}
HERE=$(cd "$(dirname "$0")" && pwd)
"$NM/.bin/esbuild" "$HERE/viewer.src.js" --bundle --format=esm --minify --target=es2019 \
  --legal-comments=eof --outfile="$HERE/../../dissection/viewer.js" --log-level=warning
ls -l "$HERE/../../dissection/viewer.js"
