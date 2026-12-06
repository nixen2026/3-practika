#!/bin/sh
set -eu
root=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
exec python3 -X utf8 "$root/src/main.py" "$@"
