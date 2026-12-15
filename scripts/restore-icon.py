
from pathlib import Path
import shutil
import re

# Original Novin Absar logo
src = Path("original-assets/ic_launcher.png")

if not src.is_file():
    raise FileNotFoundError("Novin Absar logo not found!")

res = Path("android/app/src/main/res")

# Create launcher icons for all screen densities
for density in ("mdpi", "hdpi", "xhdpi", "xxhdpi", "xxxhdpi"):
    dest = res / f"mipmap-{density}"
    dest.mkdir(parents=True, exist_ok=True)

    shutil.copy2(src, dest / "ic_launcher.png")
    shutil.copy2(src, dest / "ic_launcher_round.png")

# Adaptive icon foreground
drawable = res / "drawable-nodpi"
drawable.mkdir(parents=True, exist_ok=True)
shutil.copy2(src, drawable / "ic_launcher_foreground.png")

# Adaptive icon background color
values = res / "values"
values.mkdir(parents=True, exist_ok=True)

(values / "novinabsar_icon.xml").write_text(
    '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="novinabsar_icon_background">#0F3D2E</color>
</resources>''',
    encoding="utf-8"
)

# Adaptive icon XML files
adaptive = res / "mipmap-anydpi-v26"
adaptive.mkdir(parents=True, exist_ok=True)

icon_xml = '''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/novinabsar_icon_background"/>
    <foreground android:drawable="@drawable/ic_launcher_foreground"/>
</adaptive-icon>'''

(adaptive / "ic_launcher.xml").write_text(icon_xml, encoding="utf-8")
(adaptive / "ic_launcher_round.xml").write_text(icon_xml, encoding="utf-8")

# Update AndroidManifest.xml
manifest = Path("android/app/src/main/AndroidManifest.xml")

if not manifest.is_file():
    raise FileNotFoundError("AndroidManifest.xml not found!")

content = manifest.read_text(encoding="utf-8")

def update_application(match):
    tag = match.group(0)
    tag = re.sub(r'\s+android:icon="[^"]*"', '', tag)
    tag = re.sub(r'\s+android:roundIcon="[^"]*"', '', tag)
    tag = tag[:-1] + ' android:icon="@mipmap/ic_launcher" android:roundIcon="@mipmap/ic_launcher_round">'
    return tag

content, count = re.subn(
    r'<application\b[^>]*>',
    update_application,
    content,
    count=1
)

if count != 1:
    raise RuntimeError("Could not update Android application icon settings!")

manifest.write_text(content, encoding="utf-8")

print("Novin Absar launcher icons restored successfully!")
