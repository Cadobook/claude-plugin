#!/bin/sh
# Builds the OpenAI/ChatGPT plugin directory ZIP: Codex layout, same skills and icon as the Claude plugin.
set -eu
cd "$(dirname "$0")/.."
out="${1:-dist/cadobook-openai.zip}"
tmp=$(mktemp -d); root="$tmp/cadobook"
mkdir -p "$root/.codex-plugin" "$root/assets" "$(dirname "$out")"
cp openai/plugin.json "$root/.codex-plugin/plugin.json"
cp openai/.mcp.json "$root/.mcp.json"
cp -R skills "$root/skills"
cp assets/icon.png "$root/assets/icon.png"
cp assets/icon.png "$root/assets/logo.png"
cp LICENSE "$root/"
python3 openai/validate.py "$root" || { rm -rf "$tmp"; exit 1; }
rm -f "$out"; out_abs="$(cd "$(dirname "$out")" && pwd)/$(basename "$out")"
(cd "$tmp" && zip -qrX "$out_abs" cadobook -x '*.DS_Store')
rm -rf "$tmp"
echo "$out_abs"
