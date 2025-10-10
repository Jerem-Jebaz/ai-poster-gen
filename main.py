import requests
import json
import base64

OLLAMA_MODEL = "qwen2.5:7b-instruct"  # or "mistral:7b-instruct"
OLLAMA_URL = "http://localhost:11434/api/generate"
SD_URL = "http://127.0.0.1:7860/sdapi/v1/txt2img"

def enhance_prompt(user_input: str) -> str:
    # Enhanced system prompt for better layout-focused generation
    ollama_prompt = f"""
You are a creative poster designer working with AI image generation tools like Stable Diffusion. Your task is to transform the following event description into a visual layout concept that will be used to generate a clean, readable poster.

Focus on:
- A bold, clear **main title** for the event
- Key **event details** such as date, time, and location in readable format
- A minimal or thematic **background design**
- **Typography layout** that enhances readability

Respond in this format:
"poster with text '[TITLE]' and '[DETAILS]' on [BACKGROUND DESCRIPTION]"

Avoid extra words or artistic language. Prioritize layout structure and what text should be visible.

Event description: "{user_input}"
"""

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": ollama_prompt
    }
    response = requests.post(OLLAMA_URL, json=payload, stream=True)

    enhanced = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            if "response" in data:
                enhanced += data["response"]
    
    enhanced = enhanced.strip()
    
    # More explicit SD prompt with text emphasis
    sd15_optimized = f"text poster, {enhanced}, centered layout, clear readable text, sharp print-style typography, poster design, minimal design, professional layout, legible font, high contrast"
    
    return sd15_optimized

def generate_poster(prompt: str, outfile="poster.png"):
    # Text-focused settings for SD 1.5
    sd_payload = {
        "prompt": prompt,
        "negative_prompt": "no text, blank poster, empty poster, abstract art, blurry text, unreadable text, distorted letters, low quality, ugly, watermark",
        "steps": 30,  # More steps for text quality
        "cfg_scale": 8.5,  # Higher adherence to text prompts
        "width": 512,  # SD 1.5 native
        "height": 768,  # Portrait format
        "sampler_name": "DPM++ SDE Karras",  # Good for text generation
        "seed": -1,
        "restore_faces": False,
        "tiling": False
    }
    
    try:
        r = requests.post(SD_URL, json=sd_payload, timeout=120)
        r.raise_for_status()
        result = r.json()
        
        if 'images' in result and len(result['images']) > 0:
            image_data = result['images'][0]
            image_bytes = base64.b64decode(image_data)
            with open(outfile, "wb") as f:
                f.write(image_bytes)
            print(f"✅ Poster saved as {outfile}")
        else:
            print("❌ Error: No image generated")
            print("Response:", result)
    except requests.exceptions.RequestException as e:
        print(f"❌ Error connecting to Stable Diffusion API: {e}")
    except Exception as e:
        print(f"❌ Error generating poster: {e}")

if __name__ == "__main__":
    user_input = input("Enter event details: ")
    print("🎨 Creating poster design...")
    enhanced_prompt = enhance_prompt(user_input)
    print("✨ Design Prompt:\n", enhanced_prompt)
    print()

    print("🖼️ Generating poster with Stable Diffusion 1.5...")
    print("⏳ Creating balanced design with simple text...")
    generate_poster(enhanced_prompt)
