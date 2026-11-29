"""Add an American-female voiceover (Coqui VITS, LJSpeech voice) over a post video's existing music.
Model: /home/claude/wk/tts/tts_models--en--ljspeech--vits (from github.com/coqui-ai/TTS releases v0.6.1_models).
Needs: pip install coqui-tts[codec] torch torchaudio ; apt-get install espeak-ng.
voiceover(video_in, lines, video_out): lines = [hook, middle, cta]; music ducked to 22%."""
import os, subprocess, tempfile
_M = "/home/claude/wk/tts/tts_models--en--ljspeech--vits"
_tts = None


def _say(text, path):
    global _tts
    if _tts is None:
        from TTS.api import TTS
        _tts = TTS(model_path=f"{_M}/model_file.pth", config_path=f"{_M}/config.json")
    _tts.tts_to_file(text=text, file_path=path)


def _dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def voiceover(video_in, lines, video_out, music_vol=0.22):
    vlen = _dur(video_in)
    d = tempfile.mkdtemp()
    wavs = []
    for i, l in enumerate(lines):
        p = f"{d}/l{i}.wav"; _say(l, p); wavs.append(p)
    durs = [_dur(w) for w in wavs]
    total = sum(durs) + 0.3 + 0.4 * (len(durs) - 1) + 0.3
    tempo = max(1.0, total / vlen)
    if tempo > 1.25: raise ValueError(f"voiceover too long: {total:.1f}s for {vlen:.1f}s video")
    durs = [x / tempo for x in durs]
    starts, t = [], 0.3
    for i, x in enumerate(durs):
        if i == len(durs) - 1:  # CTA as late as possible (over the product slide)
            t = max(t, vlen - x - 0.35)
        starts.append(t); t += x + 0.4
    args = ["ffmpeg", "-v", "error", "-y", "-i", video_in]
    for w in wavs: args += ["-i", w]
    fc, labs = [], []
    for i, s in enumerate(starts):
        ms = int(s * 1000); fc.append(f"[{i+1}]atempo={tempo:.3f},adelay={ms}|{ms}[a{i}]"); labs.append(f"[a{i}]")
    fc.append("".join(labs) + f"amix=inputs={len(labs)}:normalize=0,aresample=44100,pan=stereo|c0=c0|c1=c0,volume=1.6,highpass=f=80,acompressor=threshold=-18dB:ratio=3[vo]")
    fc.append(f"[0:a]volume={music_vol}[bg];[bg][vo]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[out]")
    args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[out]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", video_out]
    subprocess.run(args, check=True)
    return round(tempo, 2), [round(s, 1) for s in starts]
