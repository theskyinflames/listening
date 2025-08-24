from pathlib import Path
import openai
import os

# Get OpenAI API key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

if not openai.api_key:
    raise ValueError("OPENAI_API_KEY environment variable is not set")

# Listening text
listening_text = """Have you ever noticed how quickly our routines can become invisible to us? 
We wake up, check our phones, drink our coffee, and begin the day almost on autopilot. 
Most of the time, we don’t even think about the choices we’re making, because they feel automatic. 
But every now and then, something disrupts that pattern — a delayed train, an unexpected conversation, 
or even just a sudden change in the weather. And in those moments, we are forced to pay attention.

This kind of interruption can actually be valuable. It reminds us that daily life is not fixed; it’s flexible, 
and we can reshape it. For example, instead of complaining about the late train, you might use that extra time 
to read a few pages of a book or listen to a podcast. Instead of scrolling endlessly on your phone, 
you could take a short walk and notice the world around you.

These small shifts won’t transform your life overnight, but they can gradually change the way you experience time. 
In fact, they can help you feel more present, more aware, and even more creative."""

# Save path
output_file = Path("listening_audio_neural.mp3")

# Generate neural TTS
with openai.audio.speech.with_streaming_response.create(
    model="gpt-4o-mini-tts",
    voice="alloy",  # female US-neutral accent
    input=listening_text,
    speed=1.0,
) as response:
    response.stream_to_file(output_file)

print(f"Audio saved to {output_file}")
