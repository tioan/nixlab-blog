#!/bin/sh
# Address and device-ID gate for every page of the blog (CI and by hand).
# Fails on any IP address, MAC address or disk name that is not an example
# value (scripts/ip-check.py, deny by default).
#
# This check cannot know real host names or domains: a list of them would
# itself be a leak in a public repository. That check runs in the private
# nixlab repo before a post is published (nixlab#1383).
set -eu
cd "$(dirname "$0")/.."
files=$(find en de -name '*.md' -o -name '*.yml' | sort)
[ -n "$files" ] || exit 0
# shellcheck disable=SC2086
exec python3 scripts/ip-check.py $files
