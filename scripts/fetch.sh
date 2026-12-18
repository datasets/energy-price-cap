#!/bin/sh
# Download Ofgem's default tariff cap level model into archive/. Ofgem posts a new
# file (under a new month folder) each quarter; pass its URL as the first argument.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
url=${1:-https://www.ofgem.gov.uk/sites/default/files/2026-11/default-tariff-cap-level.xlsx}
curl -fsSL -A "$ua" "$url" -o archive/default-tariff-cap-level.xlsx
echo "$url" > archive/source-url.txt
