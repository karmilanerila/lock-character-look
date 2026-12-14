import os

FORMULA = (
    '1) ID verbatim every prompt: "NARA 3.5-head,round face,amber eyes,crescent freckle,'
    'teal bob+white streak,mustard raincoat,red scarf,brown boots,'
    '#0E7C86/#F2B705/#C0392B,flat 2D storybook." '
    "2) Sheet: front/side/back/3-4, 6 expressions, 4 poses; freeze 4 refs. "
    '3) Shot: "[ID],[action],[place],[wide/med/close],35mm eye-level,soft window '
    'light; NEG redesign,extra fingers,costume change,text." Still first; animate '
    "approved only, image-to-video 4-5s. "
    "4) Lock seed4217, ref-image .85, LoRA/adapter .7 if supported; wardrobe/props/bg "
    "fixed; chain last frame, match eyeline+direction. "
    "5) Voice: one TTS/clone preset, age7 bright, pitch+2st, rate.95; <=12 words/4s, "
    "dialogue first, lip-sync to locked audio; ambience-38dB, music-22dB ducked, "
    "SFX on action frame. "
    "6) QC q12 frames identity/hands/flicker/palette; deflicker, RIFE24->48fps, "
    "upscale2x last; export1920x1080 CRF16, -14LUFS. "
    "7) Fix drift: ref.9+shorter; outfit: wardrobe ref; lips: re-time; "
    "flicker: deflicker; hands: regen still."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(FORMULA.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
