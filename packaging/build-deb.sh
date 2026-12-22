#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-or-later
# SPDX-FileCopyrightText: 2026 lori28167
#
# Build the .deb for the Ubuntu or Debian release this runs on. The package only fits that release's PipeWire version.
#
#   sudo apt install build-essential debhelper meson pkgconf libspa-0.2-dev libbluetooth-dev
#   packaging/build-deb.sh [OUTPUT_DIR]
set -euo pipefail

SRC=$(dirname "$(dirname "$(readlink -f "$0")")")
OUT=$(readlink -f "${1:-.}")
. /etc/os-release
WORK=$(mktemp -d)
echo "building in $WORK"

mkdir "$WORK/ssc-codec"
tar -C "$SRC" --exclude=./.git --exclude='./build*' -cf - . | tar -C "$WORK/ssc-codec" -xf -
cp -r "$SRC/packaging/debian" "$WORK/ssc-codec/debian"
cd "$WORK/ssc-codec"
# one version per release, so that the packages do not get mixed up
sed -i "1s/(\([^)]*\)) [a-z]*;/(\1~${ID}${VERSION_ID:-$VERSION_CODENAME}.1) ${VERSION_CODENAME};/" debian/changelog
dpkg-buildpackage -b -us -uc
cp "$WORK"/ssc-codec_*.deb "$OUT/"
ls -l "$OUT"/ssc-codec_*.deb
