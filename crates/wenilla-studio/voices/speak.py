"""Speaks a script: each line of a TOML file becomes a sound file, with a file of its words' times
beside it, which is what an edit's [[say]] reads.

    python speak.py script.toml voice/            # what is not there yet
    python speak.py script.toml voice/ n3 n4      # these again

A voice is described in words, never copied from anyone:

    [voice.narrator]
    is = "An old storyteller, deep warm voice, slow and grave."
    sounds = "I have watched this kingdom for a hundred years."  # said once, to settle the voice
    effect = "hall"     # none, room, hall, or an ffmpeg filter

    [[line]]
    id = "n1"
    voice = "narrator"
    text = "Nobody asked where she came from."
    how = "Quiet, almost a whisper."   # left out: the settled voice, plainly
    takes = 6

Of several takes the one is kept that says the words, in the voice, at an unhurried pace. Needs a
graphics card, `ffmpeg`, and `pip install qwen-tts faster-whisper librosa`; the first run downloads
the models. An AMD card answers to `cuda` too, with PyTorch's ROCm build. `SPEAK_DEVICE=cpu` does
without a card, slowly.
"""

import difflib
import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import librosa
import numpy as np
import soundfile
import torch
from faster_whisper import WhisperModel
from qwen_tts import Qwen3TTSModel

EFFECTS = {
    "none": "anull",
    "room": "aecho=0.9:0.75:43|89|157:0.16|0.11|0.07",
    "hall": "aecho=0.9:0.8:70|150|290:0.22|0.16|0.1",
}
# Silence off both ends, then as loud as every other voice.
TRIM = (
    "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse,"
    "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse"
)
LEVEL = "acompressor=threshold=0.1:ratio=3:makeup=2,loudnorm=I=-16:TP=-2:LRA=7"
# Letters a second of someone who is not in a hurry.
PACE = 13.5


def plain(text):
    return re.sub(r"[^a-z0-9 ]", "", text.lower().replace("-", " ")).split()


def model(kind):
    name = f"Qwen/Qwen3-TTS-12Hz-1.7B-{kind}"
    return Qwen3TTSModel.from_pretrained(name, device_map=os.environ.get("SPEAK_DEVICE", "cuda:0"), dtype=torch.bfloat16)


class Booth:
    def __init__(self, out):
        self.out = out
        self.tries = out / "takes"
        self.tries.mkdir(parents=True, exist_ok=True)
        self.design = model("VoiceDesign")
        self.clone = model("Base")
        self.ear = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=8)
        self.settled = {}

    def print_of(self, file):
        prompt = self.clone.create_voice_clone_prompt(ref_audio=str(file), x_vector_only_mode=True)
        return prompt[0].ref_spk_embedding.float().cpu().flatten()

    def settle(self, name, voice):
        """The one recording everything this voice says is held against."""
        if name not in self.settled:
            file = self.out / f"{name}.voice.wav"
            if not file.exists():
                wavs, rate = self.design.generate_voice_design(
                    text=[voice["sounds"]], language=["English"], instruct=[voice["is"]]
                )
                soundfile.write(file, wavs[0], rate)
            prompt = self.clone.create_voice_clone_prompt(
                ref_audio=str(file), ref_text=voice["sounds"]
            )
            self.settled[name] = (prompt, self.print_of(file))
        return self.settled[name]

    def hear(self, file, text):
        sound, _ = librosa.load(file, sr=16000)
        parts, _ = self.ear.transcribe(
            sound, language="en", word_timestamps=True, initial_prompt=text
        )
        return len(sound) / 16000, [w for p in parts for w in p.words]

    def speak(self, line, voice):
        prompt, print_ = self.settle(line["voice"], voice)
        n, text = line.get("takes", 5), line["text"]
        if how := line.get("how"):
            wavs, rate = self.design.generate_voice_design(
                text=[text] * n,
                language=["English"] * n,
                instruct=[f"{voice['is']} In this line: {how}"] * n,
                max_new_tokens=400,
            )
        else:
            wavs, rate = self.clone.generate_voice_clone(
                text=[text] * n,
                language=["English"] * n,
                voice_clone_prompt=prompt,
                max_new_tokens=400,
            )
        best = None
        for i, wav in enumerate(wavs):
            file = self.tries / f"{line['id']}_{i}.wav"
            soundfile.write(file, wav, rate)
            if len(wav) < rate // 4:
                continue
            seconds, words = self.hear(file, text)
            said = plain(" ".join(w.word for w in words))
            right = difflib.SequenceMatcher(None, plain(text), said).ratio()
            alike = float(torch.cosine_similarity(self.print_of(file), print_, dim=0))
            pace = abs(np.log2(max(len(text) / seconds, 1) / PACE))
            score = right + 0.8 * alike - 0.25 * max(pace - 0.35, 0)
            if best is None or score > best[0]:
                best = (score, file, right, alike)
        if best is None:
            sys.exit(f"{line['id']}: no take is long enough to be speech")
        self.finish(line, voice, best)

    def finish(self, line, voice, best):
        _, file, right, alike = best
        effect = voice.get("effect", "none")
        out = self.out / f"{line['id']}.wav"
        filters = f"aresample=48000,{TRIM},{voice.get('shape', 'anull')},{LEVEL},{EFFECTS.get(effect, effect)}"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", file, "-af", filters, "-ar", "48000", "-ac", "1", out],
            check=True,
        )
        seconds, words = self.hear(out, line["text"])
        want = line["text"].split()
        times = when(want, words, seconds)
        pairs = ", ".join(f"[{json.dumps(w, ensure_ascii=False)}, {t:.2f}]" for w, t in zip(want, times))
        text = f"seconds = {seconds:.2f}\nwords = [{pairs}]\n"
        out.with_suffix(".toml").write_text(text, encoding="utf8")
        heard = "".join(w.word for w in words).strip()
        print(f"{line['id']}  {seconds:.1f}s  words {right:.2f}  voice {alike:.2f}  {heard}", flush=True)


def when(want, heard, seconds):
    """When each word of the text comes. One that was not recognised comes between its neighbours."""
    a = ["".join(plain(w)) for w in want]
    b = ["".join(plain(w.word)) for w in heard]
    times = [None] * len(want)
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n):
            times[i + k] = heard[j + k].start
    if times[0] is None:
        times[0] = 0.0
    for i, t in enumerate(times):
        if t is None:
            j = next((j for j in range(i, len(times)) if times[j] is not None), len(times))
            then = seconds if j == len(times) else times[j]
            times[i] = times[i - 1] + (then - times[i - 1]) / (j - i + 1)
        if i:
            times[i] = max(times[i], times[i - 1] + 0.04)
    return times


def main():
    script = tomllib.loads(Path(sys.argv[1]).read_text(encoding="utf8"))
    out, only = Path(sys.argv[2]), set(sys.argv[3:])
    lines = [
        line
        for line in script["line"]
        if line["id"] in only or not only and not (out / f"{line['id']}.wav").exists()
    ]
    if lines:
        booth = Booth(out)
        for line in lines:
            booth.speak(line, script["voice"][line["voice"]])


if __name__ == "__main__":
    main()
