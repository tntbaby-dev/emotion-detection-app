# Emotion Detection Web Application

## Overview

This project is an AI-based web application that detects emotions from text using the IBM Watson NLP service.

The application:

- Sends user text to the Watson NLP Emotion Prediction API
- Formats the output with emotion scores
- Identifies the dominant emotion
- Deploys a web interface using Flask
- Includes unit testing and static code analysis

---

## Project Structure

---

## Features

- Emotion detection using Watson NLP
- Formatted output with dominant emotion
- Flask-based web deployment
- Error handling for invalid or blank input
- Unit tests using `unittest`
- Static code analysis using `pylint`

---

## Installation

Clone the repository: https://github.com/tntbaby-dev/emotion-detection-app

Install dependencies: pip install flask requests pylint

---

## Running the Application

Start the Flask server: python3 server.py

Open your browser and visit: http://127.0.0.1:5000

Example response:
{
"result": "For the given statement, the system response is 'anger': 0.01, 'disgust': 0.02, 'fear': 0.01, 'joy': 0.95 and 'sadness': 0.01. The dominant emotion is 'joy'."
}

---

## Error Handling

Blank or invalid input:
http://127.0.0.1:5000/emotionDetector?textToAnalyze=

Response:
{
"error": "Invalid text! Please try again."
}

---

## Running Unit Tests
python3 -m unittest

Expected output:
OK

---

## Static Code Analysis

Run pylint:
pylint server.py

Expected result:
Your code has been rated at 8.67/10

---

## Technologies Used

- Python 3
- Flask
- IBM Watson NLP API
- unittest
- pylint

---

## Author

Developed as part of the AI Engineering Final Project.

