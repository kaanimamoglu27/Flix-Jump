#!/usr/bin/env python3
"""Builds app/www/index.html from the web game (../oyun/index.html by default, already a single offline file with
embedded fonts) and loads ads-config.js, ads.js and native-bridge.js before the game."""
import json, os, re, sys, pathlib
# rating prompt (www/flix-review.js) asks once per app version: the version comes from env APP_VERSION or, in a GitHub Actions
# run started by hand, from its "version" input; empty in a local build (the other limits still apply)
def review_tag():
    v, ev = os.environ.get('APP_VERSION') or '', os.environ.get('GITHUB_EVENT_PATH') or ''
    if not v and os.path.isfile(ev):
        v = (json.load(open(ev, encoding='utf-8')).get('inputs') or {}).get('version') or ''
    return '<script src="flix-review.js" data-version="%s"></script>' % re.sub(r'[^0-9A-Za-z.]', '', v)
app = pathlib.Path(__file__).resolve().parent.parent
src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else app.parent / 'index.html'
s = src.read_text(encoding='utf-8')
tags = '<script src="ads-config.js"></script>\n<script src="ads.js"></script>\n<script src="native-bridge.js"></script>\n' + review_tag() + '\n<script src="flix-share.js"></script>\n<script src="flix-privacy.js"></script>\n'
# share card bridge: inline in the web page, its own file in the app
s, n = re.subn(r'<script>/\* FLIX share \*/\n.*?</script><!-- /FLIX share -->\n', '', s, flags=re.S)
if n != 1: sys.exit('share bridge not found')
if '</head>' not in s: sys.exit('no </head> in game file')
s = s.replace('</head>', tags + '</head>', 1)
left = re.findall(r'(?:src|href)="(https?://[^"]+)"', s)
if left: sys.exit('external resources still referenced: %s' % left)
(app / 'www' / 'index.html').write_text(s, encoding='utf-8')
print('www/index.html written from', src.name, len(s), 'bytes')
