#!/bin/bash
# Opens the teleprompter as its own Chrome window; falls back to your default browser.
cd "$(dirname "$0")"
F="file://$(pwd)/teleprompter.html"
if [ -d "/Applications/Google Chrome.app" ]; then
  open -na "Google Chrome" --args --app="${F// /%20}" --window-position=0,0 --window-size=1600,700
else
  open teleprompter.html
fi
