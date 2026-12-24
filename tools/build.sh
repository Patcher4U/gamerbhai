#!/bin/sh
# Full site build. Run from the project folder: sh tools/build.sh
set -e
python -I tools/gen_articles.py gta6-site
python -I tools/thin_noindex.py gta6-site
python -I tools/unpublish_wiki.py gta6-site
python -I build_zip.py
python -I tools/audit.py gta6-site
