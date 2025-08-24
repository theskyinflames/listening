# Text-to-Speech (TTS) Generator

This script uses OpenAI's Text-to-Speech API to generate high-quality audio from text content for English listening practice.

## Overview

The script converts a predefined English text passage into an MP3 audio file using OpenAI's neural TTS model. It's designed to help with English listening comprehension practice by providing clear, natural-sounding speech.

## Features

- Uses OpenAI's `gpt-4o-mini-tts` model for high-quality speech synthesis
- Female US-neutral accent (`alloy` voice)
- Generates MP3 audio files
- Configurable speech speed (currently set to 1.0x)

## Prerequisites

- Python 3.7+
- OpenAI Python library
- Valid OpenAI API key

## Installation

1. Install the required dependencies:

   ```bash
   pip install openai
   ```

2. Set up your OpenAI API key as an environment variable:
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```

## Usage

Run the script to generate the audio file:

```bash
python main.py
```

The script will:

1. Read the text content defined in the `listening_text` variable
2. Send it to OpenAI's TTS API
3. Save the generated audio as `listening_audio_neural.mp3`

## Configuration

You can modify the following parameters in `main.py`:

- **Text content**: Edit the `listening_text` variable to change what gets converted to speech
- **Voice**: Change the `voice` parameter (options: `alloy`, `echo`, `fable`, `onyx`, `nova`, `shimmer`)
- **Speed**: Adjust the `speed` parameter (0.25 to 4.0)
- **Output file**: Modify the `output_file` path

## Example Output

The script generates an MP3 file with natural-sounding speech perfect for English listening practice. The current text covers topics about daily routines and mindfulness, making it suitable for intermediate English learners.

## Error Handling

The script includes error handling for missing API keys. If the `OPENAI_API_KEY` environment variable is not set, it will raise a clear error message.

## License

This project is for educational purposes focused on English language learning.
