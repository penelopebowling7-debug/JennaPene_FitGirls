"""Adds missing Tabata coach clips to coach-voice.json (same voice as the timer coach).

Usage: python3 make_coach_voice.py names.json coach-voice.json MODEL_DIR
names.json is a list of Tabata move names exactly as they appear in data.js.
Each move gets the five lines tabata.js says: ready_, go_, half_, last_, next_.
Clips already in the pack are kept, so only what's missing is recorded.
"""
import json, sys, os, re, base64, subprocess, tempfile
import soundfile as sf
from kokoro_onnx import Kokoro

names_path, out_path, model_dir = sys.argv[1:4]
names = json.load(open(names_path))
pack = json.load(open(out_path))
clips = pack['clips']

def spoken(n):  # must match spokenName() in tabata.js
    return re.sub(r'\s*\(.*?\)', '', n).strip()

def slug(n):  # must match slug() in tabata.js
    return re.sub(r'^-+|-+$', '', re.sub(r'[^a-z0-9]+', '-', spoken(n).lower()))

LINES = {  # must match the say() text in tabata.js
    'ready_': 'Get ready! First up, {}.',
    'go_': '{}! Go!',
    'half_': 'Halfway there! {}! Go!',
    'last_': 'Last one! {}! Everything you have got!',
    'next_': 'And rest. Next up, {}.',
}

k = Kokoro(os.path.join(model_dir, 'kokoro-v1.0.onnx'), os.path.join(model_dir, 'voices-v1.0.bin'))
voice = 0.65 * k.get_voice_style('af_heart') + 0.35 * k.get_voice_style('af_bella')
tmp = tempfile.mkdtemp()
added = 0
for n in names:
    for pfx, tpl in LINES.items():
        key = pfx + slug(n)
        if key in clips:
            continue
        audio, sr = k.create(tpl.format(spoken(n)), voice=voice, speed=1.12, lang='en-us')
        wav = os.path.join(tmp, 'c.wav'); mp3 = os.path.join(tmp, 'c.mp3')
        sf.write(wav, audio, sr)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav,
            '-af', 'acompressor=threshold=-20dB:ratio=4:attack=5:release=60:makeup=4,loudnorm=I=-14:TP=-1.0:LRA=7',
            '-ar', '24000', '-ac', '1', '-b:a', '48k', mp3], check=True)
        clips[key] = base64.b64encode(open(mp3, 'rb').read()).decode()
        added += 1
        print(key, flush=True)
json.dump(pack, open(out_path, 'w'), separators=(',', ':'))
print('added', added, 'total', len(clips))
