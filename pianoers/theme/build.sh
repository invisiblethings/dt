#!/bin/sh
# Builds the shipped (minified) theme assets from the readable sources in src/.
# Edit src/screen.css and src/main.js, never the files in pianoers/assets/ (they are overwritten).
# Usage: sh build.sh        (needs Node; first run downloads esbuild)
set -e
cd "$(dirname "$0")"
ESBUILD="npx -y esbuild@0.25.0"
$ESBUILD src/screen.css --minify --target=chrome100,safari15,firefox100 --outfile=pianoers/assets/css/screen.css --log-level=warning
$ESBUILD src/finder/finder.js --bundle --minify --format=iife --target=es2018 --outfile=pianoers/assets/js/finder.js --log-level=warning
FINDER_HASH=$( (sha256sum pianoers/assets/js/finder.js 2>/dev/null || shasum -a 256 pianoers/assets/js/finder.js) | cut -c1-12)
$ESBUILD src/main.js --minify --define:__FINDER_HASH__=\"$FINDER_HASH\" --target=es2018 --outfile=pianoers/assets/js/main.js --log-level=warning
rm -f pianoers.zip
(cd pianoers && zip -qr ../pianoers.zip . -x '.*')
ls -l pianoers/assets/css/screen.css pianoers/assets/js/main.js pianoers/assets/js/finder.js pianoers.zip | awk '{print $5, $9}'
