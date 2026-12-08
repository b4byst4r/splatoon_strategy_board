"""公開用の画像を用意し、images/manifest.json を作り直すスクリプト。

使い方（リポジトリのいちばん上のフォルダで）:
    python tools/build_assets.py

- images/map/*.zip（図面集）があれば展開し、長辺 2400px の webp に縮めて
  images/map/<ルール>/ に保存します。元の zip は .gitignore で公開から外しています。
- images/main_weapon, sub_weapon, special_weapon と images/map/<ルール>/ の画像を数えて
  images/manifest.json に書き出します。アプリは起動時にこの一覧を読んで画像を自動で使います。
- 画像を足したり消したりしたら、もう一度このスクリプトを実行してください。

必要なもの: Python 3.9 以降と Pillow（pip install pillow）
"""
import io
import json
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "images"
MAP = IMG / "map"
MAX_SIDE = 2400
EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
RULES = {"エリア": "area", "ヤグラ": "yagura", "ホコ": "hoko", "アサリ": "asari"}


def zip_name(info: zipfile.ZipInfo) -> str:
    """zip 内のファイル名を正しく読む（UTF-8 フラグがなければ Shift_JIS とみなす）。"""
    if info.flag_bits & 0x800:
        return info.filename
    try:
        return info.filename.encode("cp437").decode("cp932")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return info.filename


def rule_of(text: str):
    for jp, key in RULES.items():
        if jp in text:
            return key
    return None


def extract_zips() -> None:
    for zp in sorted(MAP.glob("*.zip")):
        with zipfile.ZipFile(zp) as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                name = zip_name(info)
                base = name.replace("\\", "/").split("/")[-1]
                stem, ext = Path(base).stem, Path(base).suffix.lower()
                if ext not in EXTS - {".svg"}:
                    continue
                rule = rule_of(base) or rule_of(name) or rule_of(zp.stem) or zp.stem
                out = MAP / rule / (stem + ".webp")
                if out.exists():
                    continue
                out.parent.mkdir(parents=True, exist_ok=True)
                im = Image.open(io.BytesIO(zf.read(info)))
                im.load()
                ow, oh = im.size
                im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
                k = min(1.0, MAX_SIDE / max(ow, oh))
                if k < 1:
                    im = im.resize((round(ow * k), round(oh * k)), Image.LANCZOS)
                im.save(out, "WEBP", quality=82, method=6)
                # 射程の縮尺は元画像の幅で決まるので、元の大きさを横に書き残す
                (out.with_suffix(".json")).write_text(json.dumps({"w": ow, "h": oh}), encoding="utf-8")
                print("図面:", out.relative_to(ROOT))


def files_in(d: Path):
    if not d.is_dir():
        return []
    return sorted(p.name for p in d.iterdir() if p.is_file() and p.suffix.lower() in EXTS)


def build_manifest() -> dict:
    man = {"version": 1, "icons": {}, "maps": []}
    for kind, folder in (("main", "main_weapon"), ("sub", "sub_weapon"), ("sp", "special_weapon")):
        man["icons"][kind] = [f"{folder}/{n}" for n in files_in(IMG / folder)]
    for rd in sorted(p for p in MAP.iterdir() if p.is_dir()) if MAP.is_dir() else []:
        for n in files_in(rd):
            p = rd / n
            meta = p.with_suffix(".json")
            with Image.open(p) as im:
                iw, ih = im.size
            ow = json.loads(meta.read_text(encoding="utf-8"))["w"] if meta.exists() else iw
            # w: 元画像の幅（射程の縮尺用）、iw/h: 置いてある画像の大きさ（縦横比用）
            man["maps"].append({"file": f"map/{rd.name}/{n}", "w": ow, "iw": iw, "h": ih})
    return man


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    extract_zips()
    man = build_manifest()
    (IMG / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    n_icons = sum(len(v) for v in man["icons"].values())
    print(f"manifest.json を書き出しました（アイコン {n_icons} 枚、図面 {len(man['maps'])} 枚）")


if __name__ == "__main__":
    main()
