#!/usr/bin/env python3
"""Prepares the Android project after `npx cap add android` / `npx cap sync android`.
- AdMob app id in AndroidManifest.xml (the AdMob SDK crashes at launch without it). The id comes from env ADMOB_ANDROID_APP_ID
  or ANDROID_APP_ID in www/ads-config.js; when neither is a real id, Google's TEST app id is used (test ads only).
- portrait only, version name and code from env APP_VERSION / BUILD_NUMBER
- launcher icon from store/icon-1024.png (legacy icons and the adaptive-icon foreground)"""
import os, pathlib, re
from PIL import Image
app = pathlib.Path(__file__).resolve().parent.parent
main = app / 'android' / 'app' / 'src' / 'main'
cfg = (app / 'www' / 'ads-config.js').read_text(encoding='utf-8')
m = re.search(r"\bANDROID_APP_ID:\s*'([^']*)'", cfg)
app_id = (os.environ.get('ADMOB_ANDROID_APP_ID') or (m.group(1) if m else '')).strip()
if not re.fullmatch(r'ca-app-pub-\d{16}~\d{10}', app_id):
    app_id = 'ca-app-pub-3940256099942544~3347511713'; print('AdMob: no real Android app id, using the TEST app id')
mf = main / 'AndroidManifest.xml'; s = mf.read_text(encoding='utf-8')
if 'com.google.android.gms.ads.APPLICATION_ID' not in s:
    s = s.replace('</application>', '    <meta-data android:name="com.google.android.gms.ads.APPLICATION_ID" android:value="%s"/>\n    </application>' % app_id, 1)
if 'android:screenOrientation' not in s:
    s = s.replace('<activity', '<activity android:screenOrientation="portrait"', 1)
mf.write_text(s, encoding='utf-8')
g = app / 'android' / 'app' / 'build.gradle'; t = g.read_text(encoding='utf-8')
t = re.sub(r'versionCode \d+', 'versionCode %d' % int(os.environ.get('BUILD_NUMBER') or 1), t, 1)
t = re.sub(r'versionName "[^"]*"', 'versionName "%s"' % (os.environ.get('APP_VERSION') or '1.0'), t, 1)
g.write_text(t, encoding='utf-8')
icon = Image.open(app / 'store' / 'icon-1024.png').convert('RGBA')
for d, px in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)):
    out = main / 'res' / ('mipmap-' + d); out.mkdir(parents=True, exist_ok=True)
    icon.resize((px, px), Image.LANCZOS).save(out / 'ic_launcher.png'); icon.resize((px, px), Image.LANCZOS).save(out / 'ic_launcher_round.png')
    fg = Image.new('RGBA', (px * 108 // 48, px * 108 // 48), (0, 0, 0, 0)); side = fg.size[0]; inner = side * 72 // 108   # the adaptive icon shows the middle 72 of 108 dp
    fg.paste(icon.resize((inner, inner), Image.LANCZOS), ((side - inner) // 2, (side - inner) // 2)); fg.save(out / 'ic_launcher_foreground.png')
r, gg, b, _ = icon.getpixel((40, 40))
bg = main / 'res' / 'values' / 'ic_launcher_background.xml'
bg.write_text('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#%02X%02X%02X</color>\n</resources>\n' % (r, gg, b), encoding='utf-8')
print('Android: AdMob app id', app_id, '| version', os.environ.get('APP_VERSION'), 'code', os.environ.get('BUILD_NUMBER'))
