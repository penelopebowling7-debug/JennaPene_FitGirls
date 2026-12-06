"""Batch 66: variety for the coach voice (Pene asked for it, 5 Dec 2026).

The Tabata coach felt real; she wanted every timer to feel like that, with the
voice and the words changing so it stays fresh, Pene said as "Penny", now and
then "Penelope", and fun names for Jenna ("Jay Dog").

How it works: every clip keeps its key. Extra takes of the same moment are
stored beside it as  KEY~<tag><n>  where tag is
  a = anyone (no names), t = together, p = Pene solo, j = Jenna solo.
The app picks at random between the base clip, the a takes and the takes for
the current training mode, never the same one twice in a row.

Each take is a different read too: a slightly different blend of the same two
voices and a slightly different speed, so it sounds like one coach on
different reps, not a recording on loop.

Usage:
  python3 make_voice_variants.py timer lines.json timer-voice.json MODEL_DIR weeks...
  python3 make_voice_variants.py tabata names.json coach-voice.json MODEL_DIR
  python3 make_voice_variants.py fixnames timer-voice.json MODEL_DIR lines.json
Existing takes are kept, so it can be re-run after new weeks are added and it
only records what is missing.
"""
import json, sys, os, re, base64, subprocess, tempfile, random, time

PENNY = ['Penny', 'Penny', 'Pen', 'Penny', 'Penelope']  # Batch 69: mostly Penny, some Pen and Penelope
JEN = ['Jenna', 'Jenna', 'Jenna', 'Jay Dog', 'Jen']  # Batch 69: mostly Jenna, Jay Dog only now and then
BOTH = ['ladies', 'girls', 'Penny and Jenna', 'FitGirls', 'Pen and Jenna']
HYPE = ["Let's go!", "You've got this!", 'Strong and steady!', 'Make it count!',
        'Smooth reps!', 'Big energy!', 'Nice and controlled!', 'Own it!', 'Love it, keep going!']
CHEER_P = ['Go Penny!', 'Come on Pen!', 'Beautiful, Penelope!', "That's it Penny!", 'Go girl!']
CHEER_J = ['Go Jenna!', 'Come on Jenna!', "That's it Jen!", 'Go girl!', 'Yes Jay Dog!']
CHEER_T = ['Go girls!', 'Come on ladies!', "Let's go FitGirls!", 'Go Penny, go Jenna!', 'Love it, ladies!']
CALM_P = ['Nice work, Penny.', 'Beautiful, Penelope.', 'So strong, Pen.']
CALM_J = ['Nice work, Jenna.', 'Lovely, Jen.', 'So strong, Jenna.']
CALM_T = ['Nice work, ladies.', 'Beautiful work, girls.', 'So strong, you two.']
PROFILES = [  # (af_heart share, speed): same coach, different reads
    (0.65, 1.12), (0.80, 1.08), (0.50, 1.15), (0.72, 1.18), (0.58, 1.06), (0.88, 1.13)]


def spoken(t):  # what the voice reads: Pene is said Penny
    t = re.sub(r"\bPene\b", 'Penny', t)
    t = t.replace('E MOM', 'E-mom').replace('A M RAP', 'Am-rap')
    return re.sub(r'\s*\(.*?\)', '', t).strip()


def station(x):
    return re.sub(r'^Station (\d+): ', r'Station \1, ', x)


def timer_variants(line, rnd):
    """[(tag, text)] extra takes for one timer line."""
    pick = rnd.choice
    m = re.match(r"^(Let's go! )?Pene's turn\. (.+?)\. Jenna, (.+)\. Go!$", line)
    if m:
        x, y = m.group(2), m.group(3)
        return [('t', f"Penelope, you're up. {x}. Jenna, {y}. Go!"),
                ('t', f"Pen on {x}. Jen, {y}. Let's go!"),
                ('t', f"{x} for Penny! Jay Dog, {y}. {pick(HYPE)}")]
    # Batch 69: both working at once (pairs and rotation timers)
    m = re.match(r"^(Let's go! )?Pene, (.+?)\. Jenna, (.+)\. Go!$", line)
    if m:
        x, y = m.group(2), m.group(3)
        return [('t', f"Penelope on {x}. Jenna, {y}. Go!"),
                ('t', f"Pen, {x}. Jen, {y}. {pick(HYPE)}"),
                ('t', f"{x} for Penny, {y} for Jay Dog. Go!"),
                ('t', f"Penny, {x}. Jenna, {y}. {pick(HYPE)}")]
    if line == "Swap! Jenna's turn. Go!":
        return [('t', "Swap! Jenna, you're up. Go!"), ('t', "Swap! Over to Jen. Let's go!"),
                ('t', 'Swap! Your turn, Jay Dog. Show us how it is done!')]
    if line == 'And swap! Jenna, get set.':
        return [('t', 'And swap! Jenna, get ready.'), ('t', 'Swap over! Jen, get set up.'),
                ('t', 'Nice one Pen! Jay Dog, you are next.')]
    m = re.match(r'^Round done! (?:Big|Bigger) rest\. (\d+) seconds\.$', line)
    if m:
        n = m.group(1)
        return [('a', f'Round done! Grab some water. {n} seconds.'),
                ('a', f"That's a round! Big breath. {n} seconds rest."),
                ('p', f'Round done, {pick(PENNY)}! {n} seconds to breathe.'),
                ('j', f'Round done, {pick(JEN)}! {n} seconds to breathe.'),
                ('t', f'Round done, {pick(BOTH)}! {n} seconds rest.')]
    m = re.match(r'^Nice! Next up, (.+)\.$', line)
    if m:
        x = station(m.group(1))
        return [('a', f'Lovely. {x} is next.'), ('a', f'Great work. Get ready for {x}.'),
                ('p', f'{pick(CALM_P)} Next up, {x}.'), ('j', f'{pick(CALM_J)} Next up, {x}.'),
                ('t', f'{pick(CALM_T)} Next up, {x}.')]
    m = re.match(r'^(E MOM time!|Last minute!|Minute \d+\.) (.+)\. Go!$', line)
    if m:
        pre, x = m.group(1), m.group(2)
        return [('a', f'{pre} {x}. {pick(HYPE)}'), ('p', f'{pre} {x}. {pick(CHEER_P)}'),
                ('j', f'{pre} {x}. {pick(CHEER_J)}'), ('t', f'{pre} {x}. {pick(CHEER_T)}')]
    m = re.match(r'^Next up! (.+)\. Go!$', line) or re.match(r"^(?:Let's go! )?(.+)\. Go!$", line)
    if m and not line.startswith(('Switch!', 'Race time', 'A M RAP')):
        x = station(m.group(1))
        return [('a', f'Next up, {x}. {pick(HYPE)}'), ('a', f'{x} now! {pick(HYPE)}'),
                ('p', f'{x}, {pick(PENNY)}! {pick(HYPE)}'), ('j', f'{x}, {pick(JEN)}! {pick(HYPE)}'),
                ('t', f'{x}, {pick(BOTH)}! {pick(HYPE)}')]
    m = re.match(r'^Switch! (.+)\. Go!$', line)
    if m:
        x = m.group(1)
        return [('a', f'Switch! {x}. {pick(HYPE)}'), ('a', f'Switching to {x}. Go!'),
                ('p', f'Switch, {pick(PENNY)}! {x}. Go!'), ('j', f'Switch, {pick(JEN)}! {x}. Go!')]
    calm = bool(re.search(r'\b(rest|breathe|breath|shake it out)\b', line, re.I))
    if calm:
        return [('a', line), ('p', f'{line} {pick(CALM_P)}'), ('j', f'{line} {pick(CALM_J)}'),
                ('t', f'{line} {pick(CALM_T)}')]
    return [('a', line), ('p', f'{line} {pick(CHEER_P)}'), ('j', f'{line} {pick(CHEER_J)}'),
            ('t', f'{line} {pick(CHEER_T)}')]


def tabata_variants(kind, name, rnd):
    pick = rnd.choice
    x = name
    T = {
        'ready_': [('a', f'Okay! First up, {x}. Get set.'),
                   ('p', f'Ready {pick(PENNY)}? First up, {x}.'), ('j', f'Ready {pick(JEN)}? First up, {x}.'),
                   ('t', f'Ready {pick(BOTH)}? First up, {x}.')],
        'go_': [('a', f'{x}! {pick(HYPE)}'), ('a', f'{x}! Push it!'),
                ('p', f'{x}! {pick(CHEER_P)}'), ('j', f'{x}! {pick(CHEER_J)}'), ('t', f'{x}! {pick(CHEER_T)}')],
        'half_': [('p', f'Halfway, {pick(PENNY)}! {x}! Go!'),
                  ('j', f'Halfway, {pick(JEN)}! {x}! Go!'), ('t', f'Halfway, {pick(BOTH)}! {x}! Go!')],
        'last_': [('a', f'Last round! {x}! Empty the tank!'),
                  ('p', f'Last one, {pick(PENNY)}! {x}! Everything you have got!'),
                  ('j', f'Last one, {pick(JEN)}! {x}! Everything you have got!'),
                  ('t', f'Last one, {pick(BOTH)}! {x}! Give it everything!')],
        'next_': [('a', f'Breathe. Coming up, {x}.'),
                  ('p', f'{pick(CALM_P)} Next up, {x}.'), ('j', f'{pick(CALM_J)} Next up, {x}.'),
                  ('t', f'{pick(CALM_T)} Next up, {x}.')],
    }
    return T[kind]


TABATA_GENERIC = {
    'rest': [('a', 'And breathe.'), ('a', 'Rest. Shake it out.'), ('p', 'And rest. Nice work, Penny.'),
             ('j', 'And rest. Nice work, Jenna.'), ('t', 'And rest. Beautiful, ladies.')],
    'complete': [('a', 'Tabata done! That was seriously strong!'), ('a', 'And that is a wrap! You smashed it!'),
                 ('p', 'Tabata complete! Penelope, you absolutely smashed it!'),
                 ('j', 'Tabata complete! Jay Dog, you absolutely smashed it!'),
                 ('t', 'Tabata complete! Penny and Jenna, you absolutely smashed it!')],
    'go_generic': [('a', "Let's go!"), ('a', 'Go go go!'), ('p', 'Go Penny!'), ('j', 'Go Jenna!'), ('t', 'Go girls!')],
    'tenmore_1': [('a', 'Ten more! Dig deep!'), ('p', 'Ten more, Pen! Keep pushing!'),
                  ('j', 'Ten more, Jenna! Keep pushing!'), ('t', 'Ten more, ladies! Keep pushing!')],
    'tenmore_2': [('a', 'Ten seconds! Do not stop now!'), ('p', 'Ten seconds, Penelope! You have got this!')],
    'tenmore_3': [('a', 'Ten to go! Stay strong!'), ('j', 'Ten to go, Jen! Stay strong!'), ('t', 'Ten to go, girls! Stay strong!')],
}


class Voice:
    def __init__(self, model_dir):
        import soundfile as sf
        from kokoro_onnx import Kokoro
        self.sf = sf
        self.k = Kokoro(os.path.join(model_dir, 'kokoro-v1.0.onnx'), os.path.join(model_dir, 'voices-v1.0.bin'))
        self.h = self.k.get_voice_style('af_heart'); self.b = self.k.get_voice_style('af_bella')
        self.tmp = tempfile.mkdtemp()

    def clip(self, text, profile):
        share, speed = profile
        audio, sr = self.k.create(spoken(text), voice=share * self.h + (1 - share) * self.b, speed=speed, lang='en-us')
        wav = os.path.join(self.tmp, 'c.wav'); mp3 = os.path.join(self.tmp, 'c.mp3')
        self.sf.write(wav, audio, sr)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav,
            '-af', 'acompressor=threshold=-20dB:ratio=4:attack=5:release=60:makeup=4,loudnorm=I=-14:TP=-1.0:LRA=7',
            '-ar', '24000', '-ac', '1', '-b:a', '40k', mp3], check=True)
        return base64.b64encode(open(mp3, 'rb').read()).decode()


def tkey(t):  # must match timerVoice key() in tracker.html
    return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()


def slug(n):  # must match slug() in tabata.js
    return re.sub(r'^-+|-+$', '', re.sub(r'[^a-z0-9]+', '-', re.sub(r'\s*\(.*?\)', '', n).strip().lower()))


SAVE = {'fn': None, 'n': 0}


def add_takes(pack, base, takes, voice, rnd, deadline):
    counts = {}
    for tag, text in takes:
        counts[tag] = counts.get(tag, 0) + 1
        k = f'{base}~{tag}{counts[tag]}'
        if k in pack:
            continue
        if time.time() > deadline:
            return False
        pack[k] = voice.clip(text, rnd.choice(PROFILES[1:]))
        print(k, '|', text, flush=True)
        SAVE['n'] += 1
        if SAVE['fn'] and SAVE['n'] % 25 == 0:
            SAVE['fn']()  # save as we go, so a stop loses little
    return True


def save(pack_path, data):
    json.dump(data, open(pack_path, 'w'), separators=(',', ':'))


if __name__ == '__main__':
    mode = sys.argv[1]
    deadline = time.time() + float(os.environ.get('BUDGET', '520'))
    if mode == 'timer':
        lines_path, pack_path, model_dir, *weeks = sys.argv[2:]
        L = json.load(open(lines_path))
        lines = sorted(set(l for w in weeks + ['cues'] for l in L['perWeek'].get(w, [])))
        data = json.load(open(pack_path)); voice = Voice(model_dir); done = True
        SAVE['fn'] = lambda: save(pack_path, data)
        for line in lines:
            rnd = random.Random(line)
            if not add_takes(data['clips'], tkey(line), timer_variants(line, rnd), voice, rnd, deadline):
                done = False; break
        save(pack_path, data); print('DONE' if done else 'MORE', len(data['clips']))
    elif mode == 'tabata':
        names_path, pack_path, model_dir = sys.argv[2:5]
        names = json.load(open(names_path))
        data = json.load(open(pack_path)); voice = Voice(model_dir); done = True
        SAVE['fn'] = lambda: save(pack_path, data)
        jobs = [(g, takes) for g, takes in TABATA_GENERIC.items()]
        for n in names:
            nm = re.sub(r'\s*\(.*?\)', '', n).strip()
            for kind in ['ready_', 'go_', 'half_', 'last_', 'next_']:
                rnd = random.Random(kind + nm)
                jobs.append((kind + slug(n), tabata_variants(kind, nm, rnd)))
        for base, takes in jobs:
            rnd = random.Random(base)
            if not add_takes(data['clips'], base, takes, voice, rnd, deadline):
                done = False; break
        save(pack_path, data); print('DONE' if done else 'MORE', len(data['clips']))
    elif mode == 'fixnames':
        # Re-record base clips whose text says Pene, so it is said Penny.
        pack_path, model_dir, lines_path = sys.argv[2:5]
        L = json.load(open(lines_path))['lines']
        data = json.load(open(pack_path)); voice = Voice(model_dir); n = 0
        for line in L:
            if re.search(r'\bPene\b', line):
                data['clips'][tkey(line)] = voice.clip(line, PROFILES[0]); n += 1
                print('fixed', line, flush=True)
        save(pack_path, data); print('fixed', n)
