# SamajhSetu
### AI That Makes Sure You Understand

SamajhSetu is a multilingual, voice-first prototype designed to help people understand important spoken instructions in simple language.

## Problem
People may misunderstand important instructions at hospitals, clinics and government offices because of language barriers or complex words.

## Solution
SamajhSetu helps users:
- Select Marathi, Hindi or English.
- Speak or type an instruction.
- Break instructions into simple steps.
- Listen to the explanation.
- Create an action checklist.
- Use Understand Check to compare their response with the original instruction.

## Key Feature: Understand Check
It compares important words in the original instruction and the user's response. It is a basic word comparison, not an AI understanding score.

## Technology Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- Browser Speech Recognition
- Browser Text-to-Speech

## Run Locally
1. Install Python.
2. Install dependencies:

   pip install -r requirements.txt

3. Run the application:

   python app.py

4. Open http://127.0.0.1:5000

## Run with Docker
Use:

docker compose up --build

Open http://localhost:5000

## Safety
SamajhSetu is a prototype. It does not provide medical or legal advice and does not verify official instructions. Always confirm important details with the original source.

## Future Scope
- AI-powered explanations.
- Better multilingual speech recognition.
- More Indian languages.
- Improved understanding verification.
