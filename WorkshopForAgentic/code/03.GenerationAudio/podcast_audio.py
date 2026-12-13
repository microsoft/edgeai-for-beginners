"""Turn the approved podcast script into two-voice audio with VibeVoice-Realtime-0.5B.

VibeVoice-Realtime-0.5B is a single-speaker, English-only model. This script
synthesizes each "Speaker N:" turn with its own official voice preset and joins
the clips in script order, with a short pause between turns.
"""

import argparse
import copy
import hashlib
import re
from pathlib import Path

MODEL_ID = "microsoft/VibeVoice-Realtime-0.5B"
DEFAULT_VOICES = {"Speaker 1": "en-Emma_woman", "Speaker 2": "en-Carter_man"}
SAMPLE_RATE = 24000
TURN = re.compile(r"^\s*speaker\s*(\d+)\s*[:：]\s*(.*)$", re.IGNORECASE)
# SHA-256 of the official English voice presets in microsoft/VibeVoice at the commit
# pinned in run_vibe_voice.sh (16fb2cb1217c9934a886e1948ffb06120caa2df5).
OFFICIAL_VOICE_SHA256 = {
    "en-Carter_man": "a7bfdf1cd4939c22469bcfc6f427ae9c4467b3df46c2c14303a39c294cfc6897",
    "en-Davis_man": "67561d63bfa2153616e4c02fd967007c182593fc53738a6ad94bf5f84e8832ac",
    "en-Emma_woman": "75b15c481e0d848991f1789620aa9929c583ec2c5f701f8152362cf74498bbf8",
    "en-Frank_man": "acaa8f1a4f46a79f8f5660cfb7a3af06ef473389319df7debc07376fdc840e47",
    "en-Grace_woman": "5f0ef02a3f3cace04cf721608b65273879466bb15fe4044e46ec6842190f6bb1",
    "en-Mike_man": "afb64b580fbc6fab09af04572bbbd2b3906ff8ed35a28731a90b8681e47bdc89",
    "in-Samuel_man": "b6ec5e8cde4006aa3f26fde0422124f3296f83f5738b5b4506268855a305cb06",
}


def parse_turns(text):
    """Return [(speaker, text)] from "Speaker N: ..." lines, merging continuation lines."""
    text = text.replace("’", "'").replace("“", '"').replace("”", '"')
    turns = []
    for line in text.splitlines():
        line = line.strip()
        match = TURN.match(line)
        if match:
            speaker, words = f"Speaker {match.group(1)}", match.group(2).strip()
            if turns and turns[-1][0] == speaker:
                turns[-1] = (speaker, f"{turns[-1][1]} {words}".strip())
            else:
                turns.append((speaker, words))
        elif line and turns:
            turns[-1] = (turns[-1][0], f"{turns[-1][1]} {line}".strip())
    return [(speaker, words) for speaker, words in turns if words]


def resolve_voices(speakers, voices_dir, voice_names):
    """Map each speaker to an official voice preset file in voices_dir."""
    voices_dir = Path(voices_dir)
    paths = {}
    for speaker in speakers:
        name = voice_names.get(speaker)
        if name is None:
            raise ValueError(f"No voice assigned to {speaker}. Add it with --voice \"{speaker}=en-Grace_woman\".")
        path = voices_dir / f"{name}.pt"
        if not path.is_file():
            available = ", ".join(sorted(p.stem for p in voices_dir.glob("*.pt"))) or "none"
            raise FileNotFoundError(f"Voice '{name}' not found in {voices_dir}. Available voices: {available}")
        paths[speaker] = path
    return paths


def load_model(model_path, device):
    import torch
    from vibevoice.modular.modeling_vibevoice_streaming_inference import (
        VibeVoiceStreamingForConditionalGenerationInference,
    )
    from vibevoice.processor.vibevoice_streaming_processor import VibeVoiceStreamingProcessor

    processor = VibeVoiceStreamingProcessor.from_pretrained(model_path)
    dtype = torch.bfloat16 if device == "cuda" else torch.float32
    attention = "flash_attention_2" if device == "cuda" else "sdpa"
    device_map = device if device in ("cuda", "cpu") else None
    try:
        model = VibeVoiceStreamingForConditionalGenerationInference.from_pretrained(
            model_path, torch_dtype=dtype, device_map=device_map, attn_implementation=attention
        )
    except Exception:
        if attention != "flash_attention_2":
            raise
        print("flash_attention_2 is unavailable; falling back to SDPA, which may lower audio quality.")
        model = VibeVoiceStreamingForConditionalGenerationInference.from_pretrained(
            model_path, torch_dtype=dtype, device_map=device_map, attn_implementation="sdpa"
        )
    if device == "mps":
        model.to("mps")
    model.eval()
    model.set_ddpm_inference_steps(num_steps=5)
    return processor, model


def is_official_voice(name, data):
    """True when data is byte-for-byte the pinned official voice preset called name."""
    expected = OFFICIAL_VOICE_SHA256.get(name)
    return expected is not None and hashlib.sha256(data).hexdigest() == expected


def load_voice_prompt(path, device):
    import io
    import pickle

    import torch
    from transformers.cache_utils import DynamicCache
    from transformers.modeling_outputs import BaseModelOutputWithPast

    path = Path(path)
    # Read once so the bytes that are hashed are the bytes that are deserialized.
    data = path.read_bytes()
    try:
        with torch.serialization.safe_globals([BaseModelOutputWithPast, DynamicCache]):
            return torch.load(io.BytesIO(data), map_location=device, weights_only=True)
    except pickle.UnpicklingError:
        # Recent PyTorch can't load the bundled presets with weights_only=True
        # (microsoft/VibeVoice#392). Microsoft's temporary guidance is weights_only=False
        # only for trusted bundled presets, so the bytes must match a pinned hash.
        if not is_official_voice(path.stem, data):
            raise RuntimeError(
                f"{path} can't be loaded safely and isn't a verified official voice preset. "
                "Use one of the official English voices from the pinned microsoft/VibeVoice checkout."
            ) from None
        return torch.load(io.BytesIO(data), map_location=device, weights_only=False)


def synthesize(turns, voice_paths, model_path, device, cfg_scale, pause_seconds):
    import torch

    processor, model = load_model(model_path, device)
    prompts = {}
    clips = []
    pause = torch.zeros(int(SAMPLE_RATE * pause_seconds))
    for number, (speaker, text) in enumerate(turns, start=1):
        print(f"[{number}/{len(turns)}] {speaker} ({voice_paths[speaker].stem})")
        if len(text.split()) <= 3:
            print("  Note: turns of three words or fewer can be unstable with this model.")
        if speaker not in prompts:
            prompts[speaker] = load_voice_prompt(voice_paths[speaker], device)
        prompt = prompts[speaker]
        inputs = processor.process_input_with_cached_prompt(
            text=text, cached_prompt=prompt, padding=True, return_tensors="pt", return_attention_mask=True
        )
        inputs = {key: value.to(device) if torch.is_tensor(value) else value for key, value in inputs.items()}
        outputs = model.generate(
            **inputs,
            max_new_tokens=None,
            cfg_scale=cfg_scale,
            tokenizer=processor.tokenizer,
            generation_config={"do_sample": False},
            verbose=False,
            all_prefilled_outputs=copy.deepcopy(prompt),
        )
        if not outputs.speech_outputs or outputs.speech_outputs[0] is None:
            raise RuntimeError(f"No audio was generated for turn {number} ({speaker}).")
        if clips:
            clips.append(pause)
        clips.append(outputs.speech_outputs[0].detach().float().cpu().reshape(-1))
    return torch.cat(clips).numpy()


def default_device():
    import torch

    if torch.cuda.is_available():
        return "cuda"
    return "mps" if torch.backends.mps.is_available() else "cpu"


def parse_args(argv=None):
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--txt_path", default=here.parent / "02.Workflow-MultiAgent" / "03.Application" / "podcast.txt")
    parser.add_argument("--voices_dir", default=here / "VibeVoice" / "demo" / "voices" / "streaming_model")
    parser.add_argument("--output", default=here / "outputs" / "podcast.wav")
    parser.add_argument("--model_path", default=MODEL_ID)
    parser.add_argument("--device", choices=["cuda", "mps", "cpu"])
    parser.add_argument("--cfg_scale", type=float, default=1.5)
    parser.add_argument("--pause_seconds", type=float, default=0.4)
    parser.add_argument("--max_turns", type=int, help="Only synthesize the first N turns, for a quick test.")
    parser.add_argument(
        "--voice", action="append", default=[], metavar="SPEAKER=VOICE",
        help='Override a voice, for example --voice "Speaker 2=en-Davis_man".',
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    voice_names = dict(DEFAULT_VOICES)
    for item in args.voice:
        speaker, _, name = item.partition("=")
        voice_names[speaker.strip().title()] = name.strip()

    turns = parse_turns(Path(args.txt_path).read_text(encoding="utf-8"))
    if not turns:
        raise SystemExit(f'No "Speaker N:" lines found in {args.txt_path}.')
    if args.max_turns:
        turns = turns[: args.max_turns]
    voice_paths = resolve_voices({speaker for speaker, _ in turns}, args.voices_dir, voice_names)

    device = args.device or default_device()
    print(f"Synthesizing {len(turns)} turns with {args.model_path} on {device}")
    audio = synthesize(turns, voice_paths, args.model_path, device, args.cfg_scale, args.pause_seconds)

    from scipy.io import wavfile

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    wavfile.write(output, SAMPLE_RATE, audio)
    print(f"Saved {len(audio) / SAMPLE_RATE:.1f} seconds of AI-generated audio to {output}")


if __name__ == "__main__":
    main()
