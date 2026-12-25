#!/usr/bin/env python3
"""Build 12 original short slide videos (MP4) + SRT subtitles + thumbnails.

Source material: ../scripts/*.md (60-90s shooting scripts). Output here is a
20-second captioned slide cut per script: 5 slides x 4s, 1280x720, 24fps,
H.264 + silent AAC, burned-in text plus a sidecar .srt. All wording is
original to this repository; no screen recording, no third-party media.
Requires: ffmpeg, ffprobe, Pillow. Run: python3 build_videos.py
"""
import json, subprocess, sys, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS, SLIDE_S = 1280, 720, 24, 4
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BG, INK, MUTED = (13, 20, 38), (240, 244, 255), (168, 182, 210)
ACCENTS = [(240,193,78),(96,200,250),(140,230,160),(250,150,120),(200,160,250),
           (120,220,220),(250,210,110),(160,200,250),(250,160,190),(150,240,190),
           (230,190,120),(170,170,250)]

# slug, title, hook, three demo lines, proof, close
VIDEOS = [
 ("01-repo-tour","Repo Tour","One reference. Every agent topic, organised.",
  ["Start at the README map","Follow links by task, not by hype","Dated snapshots, honest labels"],
  "Unofficial, MIT, corrections welcome."),
 ("02-choose-your-agent","Choose Your Agent","Pick an agent by fit, not by noise.",
  ["Name the job first","Compare autonomy, tools, and price","Check what is NOT VERIFIED"],
  "Decide with evidence, then test small."),
 ("03-install-a-pack","Install a Pack","From browsing to working in minutes.",
  ["Pick a bundle for your task","Copy the files into your project","Read the licence and attribution"],
  "Original templates, ready to adapt."),
 ("04-agentref-cli","AgentRef CLI","Search the reference from your terminal.",
  ["Query agents, skills, and prompts","Filter before you open a page","Script it into your workflow"],
  "Fast lookup, no account needed."),
 ("05-compare-pricing","Compare Pricing","Prices change. Dates keep you honest.",
  ["Compare plans side by side","Note the snapshot date","Recheck before you pay"],
  "Never trust an undated price."),
 ("06-skill-quality","Skill Quality","A skill is only as good as its tests.",
  ["Look for scope and limits","Check examples and failure modes","Prefer measured over claimed"],
  "Quality is evidence, not adjectives."),
 ("07-data-api","Data API","Use the catalog as data, not just pages.",
  ["Read the machine-readable catalog","Build your own index or dashboard","Respect the MIT licence"],
  "Structured data, open by design."),
 ("08-use-case-packs","Use-Case Packs","Start from the job you actually have.",
  ["Find a pack by use case","Combine skills, prompts, templates","Adapt, do not copy blindly"],
  "Packs save setup, not thinking."),
 ("09-pairwise-comparisons","Pairwise Comparisons","Two options. One clear decision.",
  ["Compare the same criteria","Name trade-offs explicitly","Mark unconfirmed claims"],
  "A tie is an honest answer too."),
 ("10-price-alerts","Price Alerts","Know when a plan changes price.",
  ["Watch the plans you use","Diff dated snapshots","Verify on the official page"],
  "Alerts inform; officials confirm."),
 ("11-contribute","Contribute","Corrections make the reference stronger.",
  ["Cite a dated primary source","Keep wording original","Mark uncertainty honestly"],
  "Small fixes, real impact."),
 ("12-daily-expansion","Daily Expansion","The reference grows, one verified piece at a time.",
  ["New entries carry sources","Old pages get corrected","Nothing silently overwritten"],
  "Growth with a paper trail."),
]

def font(path, size): return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=fnt) <= width: cur = trial
            else: lines.append(cur); cur = word
        lines.append(cur)
    return lines

def slide(path, kicker, heading, body_lines, accent, index, total=5):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 18, H], fill=accent)
    d.ellipse([W-260, -140, W+80, 200], outline=accent, width=3)
    d.ellipse([W-190, -70, W+10, 130], outline=(50, 66, 104), width=2)
    d.text((80, 64), kicker.upper(), font=font(FONT_B, 26), fill=accent)
    y = 120
    for line in wrap(d, heading, font(FONT_B, 62), 1020):
        d.text((80, y), line, font=font(FONT_B, 62), fill=INK); y += 76
    y += 18
    for body in body_lines:
        for line in wrap(d, body, font(FONT_R, 36), 980):
            d.text((80, y), line, font=font(FONT_R, 36), fill=MUTED); y += 50
        y += 10
    # progress dots + footer
    for i in range(total):
        cx = 80 + i * 34
        d.ellipse([cx, H-72, cx+16, H-56], fill=accent if i == index else (58, 74, 110))
    d.text((80, H-44), "AI Agents - Complete - Reference  |  unofficial  |  MIT",
           font=font(FONT_R, 22), fill=(120, 136, 168))
    img.save(path)

def srt_time(s):
    return f"00:{int(s)//60:02d}:{int(s)%60:02d},000"

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"FAILED: {' '.join(map(str,cmd))}\n{r.stderr[-2000:]}")
    return r.stdout

def main():
    meta = []
    tmp = ROOT / "tools" / ".tmp"; tmp.mkdir(exist_ok=True)
    for n, (slug, title, hook, demo, proof) in enumerate(VIDEOS, 1):
        accent = ACCENTS[n-1]
        slides = [
            (f"Episode {n} of 12", title, [hook]),
            ("The problem", "Why this matters", [hook, "Guessing wastes time and money."]),
            ("The demo", "How it works", demo),
            ("The proof", "Honest by design",
             ["Dated, sourced, and marked", "NOT VERIFIED where unconfirmed."]),
            ("Close", proof, ["Repository link in the description.",
                               "MIT licence. Corrections welcome."]),
        ]
        cues = [f"This is AI Agents - Complete - Reference. Episode {n}: {title}. {hook}",
                f"Why it matters: {hook} Guessing wastes time and money.",
                "How it works: " + "; ".join(demo) + ".",
                "Everything shown is dated, sourced, and marked NOT VERIFIED where unconfirmed.",
                f"{proof} Repository link below. MIT licence. Corrections welcome."]
        segs = []
        for i, (kicker, heading, body) in enumerate(slides):
            png = tmp / f"{slug}-{i}.png"
            slide(png, kicker, heading, body, accent, i)
            if i == 0:
                Image.open(png).save(ROOT / "thumbnails" / f"{slug}.jpg", quality=88)
            seg = tmp / f"{slug}-{i}.mp4"; segs.append(seg)
            vf = (f"scale=2560:1440,zoompan=z='min(zoom+0.0009,1.07)':d={FPS*SLIDE_S}"
                  f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},"
                  f"fade=t=in:st=0:d=0.4,fade=t=out:st={SLIDE_S-0.4}:d=0.4,format=yuv420p")
            run(["ffmpeg","-y","-loop","1","-i",str(png),"-vf",vf,"-t",str(SLIDE_S),
                 "-c:v","libx264","-preset","medium","-crf","20","-r",str(FPS),str(seg)])
        lst = tmp / f"{slug}.txt"
        lst.write_text("".join(f"file '{s}'\n" for s in segs))
        out = ROOT / "mp4" / f"{slug}.mp4"
        run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(lst),
             "-f","lavfi","-i","anullsrc=channel_layout=stereo:sample_rate=48000",
             "-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","64k",
             "-shortest","-movflags","+faststart",
             "-metadata",f"title={title} - AI Agents Complete Reference",
             "-metadata","description=Unofficial MIT reference. Dated, sourced, NOT VERIFIED where unconfirmed.",
             "-metadata","language=eng", str(out)])
        srt = ROOT / "subtitles" / f"{slug}.en.srt"
        srt.write_text("\n".join(
            f"{i+1}\n{srt_time(i*SLIDE_S)} --> {srt_time((i+1)*SLIDE_S)}\n"
            + "\n".join(textwrap.wrap(c, 42)) + "\n" for i, c in enumerate(cues)),
            encoding="utf-8")
        probe = json.loads(run(["ffprobe","-v","error","-select_streams","v:0",
            "-show_entries","stream=width,height,codec_name,r_frame_rate",
            "-show_entries","format=duration,size","-of","json",str(out)]))
        st, fm = probe["streams"][0], probe["format"]
        entry = {"slug": slug, "title": title, "script": f"scripts/{slug}.md",
                 "mp4": f"mp4/{slug}.mp4", "subtitles": f"subtitles/{slug}.en.srt",
                 "thumbnail": f"thumbnails/{slug}.jpg", "hook": hook,
                 "duration_seconds": round(float(fm["duration"]), 3),
                 "width": st["width"], "height": st["height"], "codec": st["codec_name"],
                 "size_bytes": int(fm["size"]), "language": "en",
                 "licence": "MIT", "status": "produced slide cut; silent, captioned"}
        meta.append(entry)
        print(f"{slug}.mp4  {entry['duration_seconds']}s  {st['width']}x{st['height']}  {entry['size_bytes']} bytes")
    (ROOT / "metadata.json").write_text(json.dumps(
        {"series": "AI Agents - Complete - Reference (unofficial)",
         "format": "20s captioned slide cuts, 1280x720, H.264/AAC, English",
         "videos": meta}, indent=2) + "\n", encoding="utf-8")
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir()
    print(f"OK: {len(meta)} videos")

if __name__ == "__main__":
    main()
