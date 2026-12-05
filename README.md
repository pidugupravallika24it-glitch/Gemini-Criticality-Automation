# Gemini Criticality Automation

An AI-powered task analysis system built using Python, Flask, LangChain, and Google Gemini.

## Features

- Analyze tasks based on Low, Medium, and High criticality.
- Evaluate AI automation feasibility.
- Generate five advantages and five disadvantages.
- Identify risks and mitigation strategies.
- Explain human supervision requirements.
- Compare Classical AI with Quantum Computing.
- Generate practical real-world examples.

## Technologies Used

- Python
- Flask
- Google Gemini API
- LangChain
- HTML
- CSS
- JavaScript

## Setup Instructions

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `python -m pip install -r requirements.txt`

4. Create a `.env` file in the project root:

   `GOOGLE_API_KEY=your_api_key_here`

5. Run the application:

   `python app.py`

6. Open `http://127.0.0.1:5000` in your browser.

## Safety Note

For high-criticality medical tasks, the system provides informational decision support only. It does not replace qualified medical professionals or make autonomous diagnoses or treatment decisions.

## Security

API keys are stored in environment variables and must never be committed to GitHub.

## Project Status

Developed as a hackathon project.