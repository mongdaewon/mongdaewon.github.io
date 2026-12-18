# /// script
# requires-python = ">=3.11"
# ///
"""joincut.sh 가 부른다. 한 언어로 장면마다 앱을 띄워 PNG 와 axe describe-ui JSON 을 남긴다.
누를 라벨은 영어로 적고, 그 언어 값은 앱 Localizable.xcstrings 에서 찾는다.
라벨을 못 찾으면 그 화면에 보이는 라벨을 찍고 실패로 끝난다(엉뚱한 화면을 찍고 통과하지 않게)."""
import json, os, subprocess, sys, time

U, BUNDLE, LANG, OUT, APPREPO = sys.argv[1:6]
STR = json.load(open(f"{APPREPO}/Joincut/Localizable.xcstrings"))["strings"]

def L(en):
    """영어 원문 → 그 언어 화면 글자. 번역이 없으면 영어 그대로(앱도 그렇게 보인다)."""
    if LANG == "en":
        return en
    v = STR.get(en, {}).get("localizations", {}).get(LANG, {}).get("stringUnit", {}).get("value")
    return v or en

# 장면: (이름, 실행 인자, 기다릴 초, 누를 라벨들). 라벨 앞 "~" 는 앞부분만 맞으면 된다(개수가 붙는 버튼).
SCENES = [
    ("start",    ["-demoScene", "start"], 4, []),
    ("list2",    ["-demoVideos", "A.MOV,B.MOV"], 6, []),
    ("list3",    ["-demoVideos", "A.MOV,B.MOV,C.MOV"], 6, []),
    ("trim1",    ["-demoVideos", "E.MOV", "-demoScene", "partsEdit", "-demoParts", "1-6"], 12, []),
    ("trim2",    ["-demoVideos", "E.MOV", "-demoScene", "partsEdit", "-demoParts", "1-6,10.5-15"], 12, []),
    ("trim2b",   ["-demoVideos", "E.MOV", "-demoScene", "partsEdit", "-demoParts", "1-6,10.5-15"], 12, ["2/2"]),
    ("trim3",    ["-demoVideos", "E.MOV", "-demoScene", "partsEdit", "-demoParts", "1-4,6.5-9,11.5-14"], 12, []),
    ("cut2",     ["-demoVideos", "E.MOV", "-demoScene", "partsEdit", "-demoParts", "1-6,10.5-15"], 12, ["Done"]),
    ("listE",    ["-demoVideos", "E.MOV"], 6, []),
    ("parts",    ["-demoVideos", "A.MOV,B.MOV", "-demoScene", "parts"], 7, []),
    ("more",     ["-demoVideos", "E.MOV", "-demoScene", "partsEdit", "-demoParts", "1-6,10.5-15"], 12, ["Done", "More"]),
    ("gif",      ["-demoVideos", "E.MOV", "-demoScene", "gif"], 10, []),
    ("dash",     ["-demoVideos", "20261201_081500.MOV,20261201_081600.MOV,20261201_081700.MOV,20261201_081800.MOV,20261201_081900.MOV"], 7, []),
    ("mixed",    ["-demoVideos", "A.MOV,howto-small.MOV,B.MOV"], 8, []),
    ("mkv",      ["-demoVideos", "howto-h264.mkv"], 8, []),
    ("mkvbad",   ["-demoVideos", "howto-vp9-aac.mkv,B.MOV"], 8, []),
]
only = os.environ.get("SCENES", "").split()

def run(*a, **k):
    return subprocess.run(a, check=True, capture_output=True, text=True, **k).stdout

def ui():
    return json.loads(run("axe", "describe-ui", "--udid", U))

def labels(tree):
    out = []
    def walk(n):
        if n.get("AXLabel"): out.append((n["AXLabel"], n.get("type"), n["frame"]))
        for c in n.get("children", []): walk(c)
    for n in (tree if isinstance(tree, list) else [tree]): walk(n)
    return out

def tap(en):
    want = L(en.lstrip("~")); prefix = en.startswith("~")
    for _ in range(3):
        for lab, typ, f in labels(ui()):
            if lab == want or (prefix and lab.startswith(want)):
                run("axe", "tap", "-x", str(f["x"] + f["width"] / 2), "-y", str(f["y"] + f["height"] / 2), "--udid", U)
                time.sleep(1.5)
                return
        time.sleep(2)
    # 시스템이 붙인 라벨(More·Drag 등)은 iOS 가 언어별로 바꾼다 - en 촬영 때 같은 장면의 같은 자리를 누른다.
    enjson = f"{os.path.dirname(OUT)}/en/{SCENE}.json"
    if LANG != "en" and os.path.exists(enjson):
        for lab, typ, f in labels(json.load(open(enjson))):
            if lab == en.lstrip("~"):
                print(f"    '{want}' 없음 - en 자리로 누른다", file=sys.stderr)
                run("axe", "tap", "-x", str(f["x"] + f["width"] / 2), "-y", str(f["y"] + f["height"] / 2), "--udid", U)
                time.sleep(1.5)
                return
    seen = sorted({l for l, _, _ in labels(ui())})
    sys.exit(f"[{LANG}] '{want}'(영어 '{en}') 을 못 찾음. 보이는 라벨: {seen}")

todo = [s for s in SCENES if not only or s[0] in only]
for i, (name, args, wait, taps) in enumerate(todo, 1):
    SCENE = name
    print(f"  [{LANG} {i}/{len(todo)} · {i * 100 // len(todo)}%] {name}", file=sys.stderr)
    subprocess.run(["xcrun", "simctl", "terminate", U, BUNDLE], capture_output=True)
    run("xcrun", "simctl", "launch", U, BUNDLE, *args, "-AppleLanguages", f"({LANG})")
    time.sleep(wait)
    for t in taps:
        tap(t)
    time.sleep(1)
    run("xcrun", "simctl", "io", U, "screenshot", f"{OUT}/{name}.png")
    json.dump(ui(), open(f"{OUT}/{name}.json", "w"), ensure_ascii=False)
