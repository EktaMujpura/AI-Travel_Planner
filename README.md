# AI-Travel_Planner
AI Travel Planner using Gemini API, Python, JSON and Pydantic validation
AI Travel Planner

Project Overview

AI Travel Planner is a Python-based project that uses Google's Gemini AI to generate travel plans in structured JSON format.

The project validates AI-generated data using Pydantic to ensure the output follows the required format and rules.

Technologies Used

- Python
- Google Gemini API
- Pydantic
- JSON

Features

1. Generates AI-based travel plans.
2. Returns structured JSON output.
3. Validates data using a Pydantic schema.
4. Rejects invalid data.
5. Includes a retry mechanism for invalid AI responses.

Project Structure

- "main.py" – Main Python application.
- "README.md" – Project documentation.

Installation

Install the required packages:

py -m pip install pydantic google-genai

API Key Setup

Create a Gemini API key using Google AI Studio.

Set it as an environment variable named "GEMINI_API_KEY".

Do not share or upload your API key.

How to Run

Run the program:

py main.py

Enter a destination and the number of travel days when prompted.

Expected Outcome

The program generates a travel plan in JSON format and validates the data using Pydantic.

Invalid data is rejected to maintain structured and reliable output.
