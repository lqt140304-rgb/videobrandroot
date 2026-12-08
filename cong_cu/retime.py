# Retime Roblox cuts to the voice: writes thoi_luong.csv, giong_<segment>.wav and chinh_thoi_luong.lua.
# Example from one episode: edit ROOT, AI, PLAYERS, SEG, the script path and the shot count (56) for yours.
# Needs: ffmpeg, pip install faster-whisper.
import os, re, sys, csv, subprocess, wave, difflib
from pathlib import Path

ROOT = Path(r"D:\videocnglong")
OUT = ROOT / "san_xuat/lech01"
VOICE = OUT / "giong_doc"
AI = Path(r"D:\ai-local")
os.environ["HF_HOME"] = str(AI / "models/huggingface")
for name in ("cublas", "cudnn"):
    d = AI / "venv/Lib/site-packages/nvidia" / name / "bin"
    if d.is_dir():
        os.add_dll_directory(str(d))
        os.environ["PATH"] = str(d) + os.pathsep + os.environ["PATH"]
from faster_whisper import WhisperModel

SR = 44100
# player -> {sub-cut: current seconds}, read from the live place
PLAYERS = {
    "PhatCanh0120": " ".join(f"{i}:2" for i in range(1, 21)),
    "PhatCanh": "21a:1.7 21b:1.1 22a:1.7 22b:1.2 23a:1.3 23b:1 24:3.1",
    "PhatCanh2533": "25a:.8 25b:.6 25c:.6 26:2 27:2 28:2 29:2 30:2 31:2 32:2 33:2",
    "PhatCanh3445": "34:2 35:2 36a:.9 36b:1.1 37:1.5 38a:.5 38b:.5 38c:.5 39:2 40:2 41:2 42:2 43:2 44:2 45:2",
    "PhatCanh4656": "46:3 47:3 48:3 49:2 50:2 51:3 52:2 53:3 54:3 55:3 56:2",
}
SEG = {"PhatCanh0120": "01_20", "PhatCanh": "21_24", "PhatCanh2533": "25_33", "PhatCanh3445": "34_45", "PhatCanh4656": "46_56"}
PLAYERS = {p: {k: float(v) for k, v in (x.split(":") for x in s.split())} for p, s in PLAYERS.items()}
shot_of = lambda cut: int(re.match(r"\d+", cut)[0])

words = lambda s: re.findall(r"\w+", s.lower())
script = {}
for line in open(ROOT / "mau_rotoichoi/thao_luan/he_thong_chot.md", encoding="utf-8"):
    m = re.match(r"\|\s*(\d+)\s*\|", line)
    cells = [x.strip() for x in line.strip().strip("|").split("|")]
    if m and len(cells) >= 6:
        parts = re.split(r"\*\*[^*]+:\*\*", cells[4])
        script[int(m[1])] = " ".join(parts[1:]).strip()

def pcm(path):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                          check=True, capture_output=True).stdout

try:
    model = WhisperModel("large-v3-turbo", device="cuda", compute_type="int8_float16")
except Exception as e:
    print("GPU failed, using CPU:", e)
    model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")

voice, worst = {}, []
loi = [l.split("|", 2) for l in (VOICE / "loi.txt").read_text(encoding="utf-8-sig").splitlines() if l.strip()]
for k, (shots, who, text) in enumerate(loi):
    mp3 = VOICE / f"{k:02d}_{shots}_{who.replace(' ', '')}.mp3"
    data, shots = pcm(mp3), [int(x) for x in shots.split(",")]
    total = len(data) / 2 / SR
    if len(shots) == 1:
        voice[shots[0]] = data
        continue
    segs, _ = model.transcribe(str(mp3), language="vi", word_timestamps=True)
    heard = [(w, x.start, x.end) for s in segs for x in s.words for w in words(x.word)]
    want = [(w, s) for s in shots for w in words(script[s])]
    sm = difflib.SequenceMatcher(None, [w for w, _ in want], [h[0] for h in heard], autojunk=False)
    at = {a + i: b + i for a, b, n in sm.get_matching_blocks() for i in range(n)}
    worst.append((round(len(at) / len(want), 2), mp3.name))
    cuts = [0.0]
    for s in shots[:-1]:
        last = max(i for i, (_, x) in enumerate(want) if x == s)
        i = max(i for i in at if i <= last)
        j = min(i2 for i2 in at if i2 > last)
        # middle of the longest pause between the two nearest matched words
        gap = max(range(at[i], at[j]), key=lambda h: heard[h + 1][1] - heard[h][2])
        cuts.append((heard[gap][2] + heard[gap + 1][1]) / 2)
    cuts.append(total)
    assert all(b > a for a, b in zip(cuts, cuts[1:])), (mp3.name, cuts)
    for s, a, b in zip(shots, cuts, cuts[1:]):
        voice[s] = data[int(a * SR) * 2:int(b * SR) * 2]

dur, rows = {}, []
for player, cuts in PLAYERS.items():
    track = b""
    for s in sorted({shot_of(c) for c in cuts}):
        subs = {c: v for c, v in cuts.items() if shot_of(c) == s}
        old = sum(subs.values())
        clip = voice.get(s, b"")
        speak = len(clip) / 2 / SR
        new = max(old, speak + 0.15 if speak else 0)
        for c, v in subs.items():
            dur.setdefault(player, {})[c] = round(v * new / old, 3)
        real = sum(dur[player][c] for c in subs)
        start = len(track) / 2 / SR
        track += clip + b"\0\0" * max(0, round(real * SR) - len(clip) // 2)
        rows.append([SEG[player], s, round(start, 2), round(speak, 2), old, round(real, 2), script.get(s, "")])
    with wave.open(str(OUT / f"giong_{SEG[player]}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(track)
    print(SEG[player], round(len(track) / 2 / SR, 1), "s")
assert len(rows) == 56

with open(OUT / "thoi_luong.csv", "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f).writerows([["doan", "canh", "bat_dau", "giong_s", "cu_cu_s", "cu_moi_s", "loi"], *rows])

table = ",".join(f'["{p}"]={{' + ",".join(f'["{c}"]={v}' for c, v in d.items()) + "}" for p, d in dur.items())
(OUT / "chinh_thoi_luong.lua").write_text('''-- Run in Studio (Edit) after any installer: sets each cut's length to the voice. Safe to re-run.
local DUR={''' + table + '''}
local out={}
for name,d in DUR do
 local s=game.StarterPlayer.StarterPlayerScripts[name]
 local src=s.Source:gsub("%-%-RETIME BEGIN.-%-%-RETIME END\\n","")
 local list={} for k,v in d do table.insert(list,('["%s"]=%s'):format(k,v)) end
 local anchor,body="local function play","c.seconds=D[c.name] or c.seconds"
 if name=="PhatCanh" then anchor,body="local LIGHT","c[2]=D[c[1]] or c[2]" end
 local i=assert(src:find(anchor,1,true),name.." anchor")
 while i>1 and src:sub(i-1,i-1)~="\\n" do i-=1 end
 local new=src:sub(1,i-1).."--RETIME BEGIN\\ndo local D={"..table.concat(list,",").."} for _,c in CUTS do "..body.." end end\\n--RETIME END\\n"..src:sub(i)
 assert(loadstring(new,name))
 s.Source=new
 table.insert(out,name.." ok")
end
return table.concat(out,", ")
''', encoding="utf-8")
print("match ratio per merged segment (lowest first):", sorted(worst)[:5])
