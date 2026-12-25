#!/bin/sh
set -eu

rm -rf dist
mkdir -p dist
cp server.mjs signer.mjs lotus.mjs log.mjs vendor_w.js dist/
cp run.sh dist/run.sh
chmod 755 dist/run.sh

[ -f dist/server.mjs ] || { echo 'missing dist/server.mjs' >&2; exit 1; }
[ -f dist/signer.mjs ] || { echo 'missing dist/signer.mjs' >&2; exit 1; }
[ -f dist/vendor_w.js ] || { echo 'missing dist/vendor_w.js' >&2; exit 1; }
[ -f dist/run.sh ] || { echo 'missing dist/run.sh' >&2; exit 1; }
