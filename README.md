# Balanced Poster Generator (LLM + Stable Diffusion 1.5)

## Workflow
1. User enters a short description (e.g., "AI Club robotics talk at 5pm").
2. LLM (via Ollama) creates a simple, clean poster design concept.
3. Stable Diffusion 1.5 (via Automatic1111 API) generates a poster with simple text elements.
4. Balanced poster with minimal text is saved as poster.png.

## Features
- **Balanced Approach**: Simple text areas without gibberish
- **Clean Design**: Professional layouts with minimal elements
- **SD 1.5 Optimized**: Tuned settings to reduce text artifacts
- **Quality Control**: Negative prompts to prevent distorted text
- **Local & Private**: Everything runs on your machine

## Setup
1. Install Automatic1111 WebUI and put a Stable Diffusion 1.5 checkpoint in models/Stable-diffusion/.
2. Install Ollama and pull a model:
   ```
   ollama pull qwen2.5:7b-instruct
   ```
   or
   ```
   ollama pull mistral:7b-instruct
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Run
1. Start Automatic1111 WebUI (webui-user.bat).
2. Start Ollama (runs automatically).
3. Run:
   ```
   python main.py
   ```
4. Poster will be saved as poster.png (512x768 resolution).

## SD 1.5 Optimizations
- **Controlled Text Generation**: Allows simple text while preventing gibberish
- **Quality Negative Prompts**: Blocks distorted and unreadable text
- **Balanced Settings**: 25 steps with DPM++ 2M Karras for quality
- **Clean Layout Focus**: Emphasizes simple, professional designs
- **Native Resolution**: 512x768 for optimal SD 1.5 performance