# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""joincut.sh 가 찍은 원본(build/howto-shots/joincut/<언어>/)에 빨간 박스·번호·말풍선을 그려
content/apps/joincut/how-to/ 에 넣는다. en 은 <이름>.jpg, 다른 언어는 <이름>.<언어>.jpg.

  uv run scripts/howto-shots/joincut-figs.py [언어...]

좌표는 그 언어 describe-ui 에서 라벨(앱 xcstrings 로 번역)로 찾고, 못 찾으면 en 의 같은 자리(글자 없는
손잡이 등은 언어와 상관없이 자리가 같다)를 쓴다. 둘 다 없으면 실패로 끝난다.
번호는 본문 단계 번호와 같아야 한다 - 본문을 고치면 여기 num 도 고친다."""
import importlib.util, json, os, re, subprocess, sys
from pathlib import Path
from PIL import ImageFont

SITE = Path(__file__).resolve().parents[2]
RAW = SITE / "build/howto-shots/joincut"
DEST = SITE / "content/apps/joincut/how-to"
APP = Path.home() / "repository/mobile/ios/ios-joincut/Joincut/Localizable.xcstrings"
spec = importlib.util.spec_from_file_location("annotate", Path.home() / ".agents/skills/hand-diagram/annotate.py")
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
STR = json.load(open(APP))["strings"]
H = 956  # 화면 높이(pt)
CROP = 400  # 표시할 곳 주변만 자른다(AGENTS: 전체 화면이면 폰에서 말풍선 글자가 안 읽힌다)

def L(en, lang):
    if lang == "en": return en
    return STR.get(en, {}).get("localizations", {}).get(lang, {}).get("stringUnit", {}).get("value") or en

def elems(lang, scene):
    out = []
    def walk(n):
        if isinstance(n, list):
            for x in n: walk(x)
            return
        f = n["frame"]
        out.append((n.get("AXLabel") or "", n.get("type"), (f["x"], f["y"], f["width"], f["height"])))
        for c in n.get("children", []): walk(c)
    walk(json.load(open(RAW / lang / f"{scene}.json")))
    return out

def find(lang, scene, key, nth=0, typ=None):
    """key: 영어 라벨. '%lld' 는 숫자 자리. 시트 뒤에 깔린 같은 이름(목록의 Close 등)을 피하려 typ·nth 로 고른다."""
    def match(lab, k):
        pat = re.escape(L(k, lang)).replace(re.escape("%lld"), r"\d+")
        return re.fullmatch(pat, lab)
    hits = [r for lab, t, r in elems(lang, scene) if match(lab, key) and (typ is None or t == typ)]
    if len(hits) > nth: return hits[nth]
    if lang != "en": return find("en", scene, key, nth, typ)
    sys.exit(f"[{lang}/{scene}] '{key}' 없음. 보이는 라벨: {sorted({l for l, _, _ in elems(lang, scene) if l})}")

def union(*rs):
    x0 = min(r[0] for r in rs); y0 = min(r[1] for r in rs)
    x1 = max(r[0] + r[2] for r in rs); y1 = max(r[1] + r[3] for r in rs)
    return (x0, y0, x1 - x0, y1 - y0)

T = lambda en, ko, ja: {"en": en, "ko": ko, "ja": ja}

# (파일 이름, 장면, 표시할 곳(언어 → 사각형), 번호, 말풍선, [덧붙일 표시: (곳, 말풍선)])
def F(lang):
    f = lambda scene, *a, **k: find(lang, scene, *a, **k)
    handles = lambda s: union(f(s, "Compact Left Chevron"), f(s, "Compact Right Chevron"))
    return [
        ("jc-choose-photos", "start", f("start", "Choose from Photos"), "1", T("Choose from Photos", "사진에서 선택", "写真から選択"), []),
        ("jc-choose-files", "start", f("start", "Choose from Files"), "1", T("Choose from Files", "파일에서 선택", "ファイルから選択"), []),
        ("jc-trim", "listE", f("listE", "Trim", typ="Button"), "2", T("Trim (scissors)", "자르기(가위)", "トリミング（はさみ）"), []),
        ("jc-handles", "trim1", handles("trim1"), "3", T("Drag the yellow handles", "노란 손잡이를 끌기", "黄色いハンドルをドラッグ"), []),
        # 「2번 구간」 말풍선은 띠 왼쪽(영상 프레임 위)에 - 아래에 두면 빈 구간 추가 카드를 2번 구간으로 읽는다
        ("jc-add-segment", "trim2b", f("trim2b", "Add segment", typ="Button"), "4", T("Add segment", "구간 추가", "区間を追加"),
            [(handles("trim2b"), T("Part 2", "2번 구간", "2つ目の区間"), handles("trim2b")[0] - 50)]),
        ("jc-done", "trim2b", f("trim2b", "Done", typ="Button"), "5", T("Tap ✓", "✓ 누르기", "✓をタップ"), []),
        ("jc-merge-cut", "cut2", f("cut2", "Merge into one", typ="Button"), "6", T("Merge into one", "하나로 합쳐 저장", "1本につなげて保存"), []),
        ("jc-parts-3", "trim3", union(f("trim3", "1/3"), f("trim3", "Close", 3, typ="Button"), f("trim3", "00:02.50", 1)), "2", T("One part per piece", "남길 곳마다 구간 하나", "残す所ごとに区間を1つ"), []),
        ("jc-reorder", "list3", f("list3", "Drag", nth=1, typ="Image"), "2", T("Hold and drag", "꾹 눌러 끌기", "長押しでドラッグ"), []),
        ("jc-merge-whole", "list3", f("list3", "Merge into one", typ="Button"), "3", T("Merge into one", "하나로 합쳐 저장", "1本につなげて保存"), []),
        ("jc-trim-each", "list2", union(f("list2", "Trim", 0, typ="Button"), f("list2", "Trim", 1, typ="Button")), "2", T("Trim each video", "영상마다 자르기", "動画ごとにトリミング"), []),
        ("jc-sort", "dash", f("dash", "Sort", typ="Button"), "2", T("Sort", "정렬", "並べ替え"), []),
        ("jc-mixed", "mixed", f("mixed", "Only %lld matched · the rest keep original quality"), "", T("How many get converted", "변환되는 영상 수", "変換される本数"), []),
        ("jc-more", "cut2", f("cut2", "More", typ="PopUpButton"), "2", T("Tap ...", "... 누르기", "…をタップ"), []),
        ("jc-save-separately", "more", f("more", "Save separately (%lld)"), "3", T("Save separately", "구간별로 따로 저장", "個別に保存"), []),
        ("jc-export-gif", "more", f("more", "Export GIF"), "2", T("Export GIF", "GIF 내보내기", "GIFを書き出す"), []),
        ("jc-gif-save", "gif", f("gif", "Save GIF", typ="Button"), "3", T("Save GIF", "GIF 저장", "GIFを保存"), []),
        ("jc-mkv-refused", "mkvbad", union(f("mkvbad", "VP9"), f("mkvbad", "Save it with H.264 or HEVC (H.265) video and AAC audio and it will load losslessly.")), "", T("Says what to change", "무엇을 바꿀지 알려 줌", "変える所を表示"), []),
        ("jc-mkv", "mkv", union(f("mkv", "1", typ="StaticText"), f("mkv", "Drag", typ="Image"), f("mkv", "H.264")), "", T("MKV opens as is", "MKV도 그대로 열림", "MKVもそのまま開く"), []),
    ]

NEAR = {"jc-choose-files": "bottom", "jc-more": "top", "jc-save-separately": "top", "jc-export-gif": "top", "jc-gif-save": "top", "jc-mkv": "top", "jc-parts-3": "bottom", "jc-add-segment": "bottom"}
AX = {"jc-save-separately": -30}  # 화살표를 박스 오른쪽 끝에서 30pt 안쪽으로(메뉴 윗 항목 글자를 피한다)

def draw(lang):
    only = os.environ.get("FIGS", "").split()
    if lang == "ja":
        A.font = lambda s: ImageFont.truetype("/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc", s)
    for name, scene, box, num, text, extras in F(lang):
        if only and name not in only: continue
        cy = box[1] + box[3] / 2
        y0 = int(min(max(cy - CROP / 2, 0), H - CROP))
        band = "top" if cy > y0 + CROP / 2 else "bottom"
        if name in NEAR:  # 화살표가 다른 버튼·메뉴 글자를 가로지르지 않게 말풍선을 표시 곳 바로 옆에 둔다
            band = NEAR[name]
            y0 = int(box[1] - 50) if band == "top" else int(box[1] + box[3] + 50 - CROP)
            y0 = min(max(y0, 0), H - CROP)
        y1 = y0 + CROP
        ex = [(e[0], e[1][lang], e[2] if len(e) > 2 else "below") for e in extras]
        out = DEST / (f"{name}.jpg" if lang == "en" else f"{name}.{lang}.jpg")
        tmp = RAW / lang / f"_{name}.png"
        A.annotate(str(RAW / lang / f"{scene}.png"), str(tmp), y0, y1, box, text[lang], num=num or None, band=band, extras=ex,
                   ax=box[0] + box[2] + AX[name] if name in AX else None)
        subprocess.run(["magick", str(tmp), "-resize", "600x", "-quality", "82", str(out)], check=True)
        tmp.unlink()
        print(out.relative_to(SITE))

for lang in sys.argv[1:] or ["en", "ko", "ja"]:
    draw(lang)
