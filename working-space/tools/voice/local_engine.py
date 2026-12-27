"""Make voices without the Voicebox app: the same two models, run directly on the CPU.

Used by render_dialogue.py --engine local, mainly on a Linux runner. Speakers come from
voicebox_voices.json, so a script sounds like the same cast. Setup: tools/ci/setup-env.sh voice.
"""

from __future__ import annotations

import hashlib
import os
import re
import tempfile
import zipfile
from pathlib import Path

os.environ.setdefault("TQDM_DISABLE", "1")   # one progress bar per line would fill the log

HERE = Path(__file__).resolve().parent
PROFILE_ZIP = {"Narron": HERE / "profile-narron.voicebox.zip"}
# Pinned, so a run next month sounds like the one Narron approved.
CHATTERBOX = ("ResembleAI/chatterbox-turbo", "749d1c1a46eb10492095d68fbcf55691ccf137cd")
KOKORO = ("hexgrad/Kokoro-82M", "f3ff3571791e39611d31c381e3a41a3af07b4987")
MAX_CHARS = 280   # Chatterbox drifts on long text, so a long turn is read sentence by sentence


SHORT_WORDS = 5   # "You work. We work. They work." in one breath makes Chatterbox say "we work" twice
BREATH = 0.25     # seconds between two pieces


def alike(a: str, b: str) -> bool:
    """Two short sentences of one drill: they share a word, or both have the same two or three words' shape."""
    x, y = (re.findall(r"[a-z]+", s.lower().replace("’", "'").replace("'", "")) for s in (a, b))
    if max(len(x), len(y)) > SHORT_WORDS:
        return False
    return bool(set(x) & set(y)) or 2 <= len(x) == len(y) <= 3


def pieces(text: str, limit: int = MAX_CHARS, drills: bool = True) -> list[str]:
    """Whole sentences, joined while they stay under the limit. Short sentences that are alike are read one by one.

    A single word is too little for the model to read well, so it stays with the sentence before it.
    """
    sentences = [s.strip() for s in re.findall(r".+?(?:[.!?]+[\"'”’]*(?=\s|$)|$)", text) if s.strip()]
    out: list[str] = []
    for i, sentence in enumerate(sentences):
        fits = bool(out) and len(out[-1]) + 1 + len(sentence) <= limit
        apart = drills and i > 0 and len(sentence.split()) > 1 and any(
            alike(sentences[k], sentences[k + 1]) for k in (i - 2, i - 1, i) if 0 <= k < len(sentences) - 1)
        if fits and not apart:
            out[-1] += " " + sentence
        else:
            out.append(sentence)
    return out


class LocalBackend:
    parts_suffix = "local-parts"

    def __init__(self) -> None:
        self._chatterbox: dict[str, object] = {}
        self._kokoro = None

    def resolve(self, name: str, spec: dict) -> tuple[str, str]:
        if "kokoro" in spec:
            return f"local:{KOKORO[1][:8]}:{spec['kokoro']}", "kokoro"
        if spec["engine"] != "chatterbox_turbo" or spec["profile"] not in PROFILE_ZIP:
            raise SystemExit(f"{name}: the local engine has no voice '{spec['profile']}' ({spec['engine']}).")
        return f"local:{CHATTERBOX[1][:8]}:{spec['profile']}", "chatterbox_turbo"

    def reading(self, engine: str, text: str) -> str:
        """Goes into the name of a recording: a drill recorded in one breath before 2026-12-27 is recorded again."""
        return "" if engine == "kokoro" or pieces(text) == pieces(text, drills=False) else "|one by one"

    def generate(self, voice_id: str, engine: str, text: str, out: Path) -> None:
        import numpy as np
        import soundfile as sf
        import torch

        voice = voice_id.rsplit(":", 1)[1]
        # A fixed seed per line: the same words give the same reading. NARRON_TAKE=2 asks for another one.
        take = os.environ.get("NARRON_TAKE", "1")
        torch.manual_seed(int(hashlib.sha1(f"{take}|{voice_id}|{text}".encode()).hexdigest()[:8], 16))
        if engine == "kokoro":
            waves = [np.asarray(r.audio) for r in self._load_kokoro()(text, voice=voice, speed=1.0)]
        else:
            model = self._load_chatterbox(voice)
            waves = []
            for piece in pieces(text):
                waves += [np.zeros(int(24000 * BREATH), dtype="float32")] if waves else []
                waves.append(model.generate(piece).squeeze(0).numpy())
        partial = out.with_suffix(".partial")
        sf.write(partial, np.concatenate(waves), 24000, format="WAV", subtype="PCM_16")
        partial.replace(out)

    def _load_kokoro(self):
        if self._kokoro is None:
            from huggingface_hub import snapshot_download
            from kokoro import KModel, KPipeline

            home = Path(snapshot_download(KOKORO[0], revision=KOKORO[1], allow_patterns=["*.json", "*.pth", "voices/a*.pt"]))
            model = KModel(repo_id=KOKORO[0], config=str(home / "config.json"), model=str(home / "kokoro-v1_0.pth")).eval()
            pipe = KPipeline(lang_code="a", repo_id=KOKORO[0], model=model)
            self._kokoro = lambda text, voice, speed: pipe(text, voice=str(home / "voices" / f"{voice}.pt"), speed=speed)
        return self._kokoro

    def _load_chatterbox(self, profile: str):
        if profile not in self._chatterbox:
            from chatterbox.tts_turbo import ChatterboxTurboTTS
            from huggingface_hub import snapshot_download

            home = snapshot_download(CHATTERBOX[0], revision=CHATTERBOX[1],
                                     allow_patterns=["*.safetensors", "*.json", "*.txt", "*.pt"])
            model = ChatterboxTurboTTS.from_local(home, "cpu")
            with zipfile.ZipFile(PROFILE_ZIP[profile]) as z, tempfile.TemporaryDirectory() as tmp:
                sample = next(n for n in z.namelist() if n.endswith(".wav"))
                model.prepare_conditionals(z.extract(sample, tmp))
            self._chatterbox[profile] = model
        return self._chatterbox[profile]
