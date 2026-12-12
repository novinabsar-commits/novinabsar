
from pathlib import Path
import shutil

src = Path("original-assets/ic_launcher.png")

if not src.exists():
    raise FileNotFoundError("Original Novin Absar icon not found")

res = Path("android/app/src/main/res")

# Standard launcher icons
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
    """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="novinabsar_icon_background">#202020</color>
</resources>
""",
    encoding="utf-8"
)

# Adaptive icon definitions
adaptive = res / "mipmap-anydpi-v26"
adaptive.mkdir(parents=True, exist_ok=True)

icon_xml = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/novinabsar_icon_background"/>
    <foreground android:drawable="@drawable/ic_launcher_foreground"/>
</adaptive-icon>
"""

(adaptive / "ic_launcher.xml").write_text(icon_xml, encoding="utf-8")
(adaptive / "ic_launcher_round.xml").write_text(icon_xml, encoding="utf-8")

print("Novin Absar standard and adaptive icons restored successfully.")
