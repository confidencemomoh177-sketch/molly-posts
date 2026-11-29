"""Add an American female voice-over (Kokoro af_heart, offline) over a video's existing music.
Usage (batch): python3 add_voiceover.py <model_dir> <jobs.json>   jobs = [[video.mp4, [line, line, ...]], ...]
Music is lowered to 0.22, voice at 1.6 from 0.4 s; if the voice is longer, the last frame is held so the video
ends ~1 s after the voice; 1.2 s audio fade-out. Original kept as video_novo.mp4. Charlize approved this style 2026-11-29."""
import sys, json, os, shutil, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
md, jobs = sys.argv[1], json.load(open(sys.argv[2]))
k = Kokoro(f"{md}/kokoro-v1.0.onnx", f"{md}/voices-v1.0.bin")
for video, lines in jobs:
    d = os.path.dirname(video); src = os.path.join(d, 'video_novo.mp4')
    if not os.path.exists(src): shutil.copy(video, src)
    parts = []
    for l in lines:
        a, sr = k.create(l, voice="af_heart", speed=0.95, lang="en-us")
        parts += [a, np.zeros(int(sr * 0.4), dtype=a.dtype)]
    v = np.concatenate(parts); wav = os.path.join(d, 'voice.wav'); sf.write(wav, v, sr)
    vd = len(v) / sr
    dur = float(json.loads(subprocess.check_output(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", src]))["format"]["duration"])
    total = max(dur, vd + 0.4 + 1.0); pad = max(0, total - dur)
    fc = (f"[0:v]tpad=stop_mode=clone:stop_duration={pad:.2f}[v];[0:a]apad,atrim=0:{total:.2f},volume=0.22[m];"
          f"[1:a]adelay=400|400,volume=1.6[s];[m][s]amix=inputs=2:normalize=0:duration=first,afade=t=out:st={total-1.2:.2f}:d=1.2[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-i", wav, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", "-t", f"{total:.2f}", video], check=True)
    open(os.path.join(d, 'vo.txt'), 'w').write('\n'.join(lines) + '\n'); os.remove(wav)
    print(f"{video}: voice {vd:.1f}s, video {total:.1f}s", flush=True)
