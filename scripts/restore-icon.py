from pathlib import Path
import shutil
src=Path('original-assets/ic_launcher.png')
if src.exists():
    for density in ('mdpi','hdpi','xhdpi','xxhdpi','xxxhdpi'):
        dest=Path('android/app/src/main/res')/f'mipmap-{density}'
        dest.mkdir(parents=True,exist_ok=True)
        shutil.copy2(src,dest/'ic_launcher.png')
        shutil.copy2(src,dest/'ic_launcher_round.png')
