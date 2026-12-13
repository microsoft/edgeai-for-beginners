#!/bin/bash

# Generates podcast audio with Microsoft's official VibeVoice-Realtime-0.5B model.
# The model speaks one voice at a time, so podcast_audio.py synthesizes each
# "Speaker N:" turn with its own official voice preset and joins the clips.

set -e  # Exit on error

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VIBEVOICE_COMMIT="16fb2cb1217c9934a886e1948ffb06120caa2df5"
cd "$SCRIPT_DIR"

echo "Step 1: Getting the official microsoft/VibeVoice repository..."
if [ ! -d "VibeVoice" ]; then
    git clone https://github.com/microsoft/VibeVoice.git
fi
git -C VibeVoice fetch --quiet origin "$VIBEVOICE_COMMIT"
git -C VibeVoice checkout --quiet "$VIBEVOICE_COMMIT"

echo "Step 2: Installing the VibeVoice streaming TTS dependencies..."
python -m pip install -e "./VibeVoice[streamingtts]"

echo "Step 3: Generating audio from podcast.txt..."
python podcast_audio.py \
    --txt_path ../02.Workflow-MultiAgent/03.Application/podcast.txt \
    --voices_dir VibeVoice/demo/voices/streaming_model \
    --output outputs/podcast.wav \
    "$@"

echo "Audio generation complete! The file is AI-generated speech: disclose this when you share it."
