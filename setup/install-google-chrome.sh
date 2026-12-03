#!/usr/bin/env bash
# Install or update stable Chrome for the current Debian cloud user. No root required.
set -euo pipefail
umask 077
arch=$(dpkg --print-architecture)
case "$arch" in amd64|arm64) ;; *) echo "Unsupported Chrome architecture: $arch" >&2; exit 1;; esac

base_url=https://dl.google.com/linux/chrome/deb
root="${HOME}/.local/opt/cloud-google-chrome"
launcher="${HOME}/.local/bin/google-chrome"
apps="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
desktop="$apps/cloud-google-chrome.desktop"
mkdir -p "$root" "$(dirname "$launcher")" "$apps"
exec 9>"$root/install.lock"
flock -x 9

# Avoid replacing an independently installed launcher.
if [[ -e "$launcher" || -L "$launcher" ]]; then
  [[ "$(readlink "$launcher")" = "$root/current/google-chrome" ]] ||
    { echo "An existing installation owns $launcher" >&2; exit 1; }
fi
if [[ -e "$desktop" ]] && ! grep -qxF 'X-CloudChromeInstaller=true' "$desktop"; then
  echo "An existing installation owns $desktop" >&2
  exit 1
fi

stage=$(mktemp -d "$root/.install.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
cd "$stage"
get() { curl -fsSL --proto '=https' --proto-redir '=https' --max-time 240 --retry 2 "$1" -o "$2"; }

mkdir -m 700 keyring
get https://dl.google.com/linux/linux_signing_key.pub key
gpg --quiet --batch --homedir "$stage/keyring" --import key
get "$base_url/dists/stable/InRelease" InRelease
gpg --quiet --batch --homedir "$stage/keyring" --status-fd 3 --decrypt InRelease 3>signature >Release
awk '$2 == "VALIDSIG" && $NF == "EB4C1BFD4F042F6DDDCCEC917721F63BD38B4796" {ok=1} END {exit !ok}' signature

index="main/binary-$arch/Packages.gz"
get "$base_url/dists/stable/$index" Packages.gz
hash=$(awk -v path="$index" 'length($1) == 64 && $3 == path {print $1}' Release)
[[ "$hash" =~ ^[a-f0-9]{64}$ ]]
printf '%s  Packages.gz\n' "$hash" | sha256sum -c --status
gzip -dc Packages.gz | awk 'BEGIN {RS=""; ORS="\n"} /^Package: google-chrome-stable\n/ {print}' >entry
version=$(sed -n 's/^Version: //p' entry)
filename=$(sed -n 's/^Filename: //p' entry)
hash=$(sed -n 's/^SHA256: //p' entry)
[[ "$version" =~ ^[0-9.]+-[0-9]+$ && "$hash" =~ ^[a-f0-9]{64}$ ]]
[[ "$filename" = "pool/main/g/google-chrome-stable/google-chrome-stable_${version}_${arch}.deb" ]]

if [[ ! -x "$root/$version/google-chrome" ]]; then
  get "$base_url/$filename" chrome.deb
  printf '%s  chrome.deb\n' "$hash" | sha256sum -c --status
  dpkg-deb -x chrome.deb extract
  mv extract/opt/google/chrome "$root/$version"
fi
program="$root/$version/google-chrome"
"$program" --version

# Exercise the browser's normal sandbox with a throwaway local page before switching versions.
timeout 30 "$program" --headless --disable-gpu --disable-background-networking \
  --no-first-run --no-default-browser-check --user-data-dir="$stage/test-profile" \
  --dump-dom 'data:text/html,<title>Chrome test</title><p>Chrome ready</p>' \
  >smoke-test.html 2>browser.log || { cat browser.log >&2; exit 1; }
grep -Fq '<p>Chrome ready</p>' smoke-test.html

ln -s "$root/$version" current-link
mv -Tf current-link "$root/current"
if [[ ! -L "$launcher" ]]; then ln -s "$root/current/google-chrome" "$launcher"; fi
cat >launcher.desktop <<DESKTOP
[Desktop Entry]
Type=Application
Name=Google Chrome
Exec="$launcher" %U
Icon=$root/current/product_logo_128.png
Terminal=false
Categories=Network;WebBrowser;
X-CloudChromeInstaller=true
DESKTOP
install -m 644 launcher.desktop "$desktop"
printf 'Verified Google Chrome. Launch with %s or the Google Chrome application menu entry.\n' "$launcher"
