# Đọc lời theo loi.txt (mỗi dòng: cảnh|vai|lời). File mp3 đã có thì bỏ qua, chạy lại không tốn thêm.
# Đặt khóa vibi vào biến môi trường VIBI_KEY. Không ghi khóa vào file trong repo.
import os, sys, time, requests

B = "https://api.vibi.pro/v1/"
H = {"xi-api-key": os.environ["VIBI_KEY"]}
sys.stdout.reconfigure(encoding="utf-8")

def eleven(voice, stability, speed):
    return voice, lambda t: dict(text=t, model_id="eleven_v4", provider="elevenlabs", language_code="vi",
                                 voice_settings=dict(stability=stability, speed=speed))

VOICES = {  # đổi theo giọng của bạn
    "VO": eleven("RiHLFCTmvL5QydMf5mQl", 0.3, 1.15),
    "Tôi": eleven("RiHLFCTmvL5QydMf5mQl", 0.3, 1.15),
}
LIMIT = 2500  # trần ký tự mỗi lần chạy, tránh tốn nhầm

lines = [l.rstrip("\r\n").split("|", 2) for l in open("loi.txt", encoding="utf-8-sig") if l.strip()]
todo = []
for k, (shots, who, text) in enumerate(lines):
    name = f"{k:02d}_{shots}_{who.replace(' ', '')}"
    if not os.path.exists(name + ".mp3"):
        todo.append((name, who, text))
chars = sum(len(t) for *_, t in todo)
print("se gui", chars, "ky tu,", len(todo), "doan")
if chars > LIMIT:
    sys.exit("Vuot tran, dung lai")

jobs = []
for name, who, text in todo:
    voice, body = VOICES[who]
    r = requests.post(B + "text-to-speech/" + voice, headers=H, json=body(text), timeout=60)
    if r.status_code == 202:
        jobs.append((name, r.json()["id"]))
    else:
        print("LOI", name, r.status_code, r.text[:200])

start = time.time()
while jobs and time.time() - start < 900:
    time.sleep(5)
    for name, job in jobs[:]:
        d = requests.get(B + "history/" + job, headers=H, timeout=60).json()
        if d["status"] == "completed":
            url = d["result"]["audio_url"]
            audio = requests.get(url, headers=H if url.startswith(B[:20]) else {}, timeout=60).content
            open(name + ".mp3", "wb").write(audio)
            jobs.remove((name, job))
        elif d["status"] == "failed":
            print("HONG", name, d.get("error"))
            jobs.remove((name, job))
print("con treo:", jobs)
