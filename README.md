# AI Intern — Pre-Hiring Take-Home Assignment

This repository contains my solutions to the AI Intern pre-hiring take-home assignment. It covers Python data cleaning, basic NLP, API integration, error handling, prompt engineering, RAG concepts, and AI safety.

## Project Tasks

### Task 1: Python Data Cleaning & Basic NLP

- Clean and preprocess support ticket data.
- Handle duplicate and invalid entries.
- Remove HTML content and unnecessary text.
- Perform basic NLP preprocessing.
- Identify frequently occurring keywords.
- Save the cleaned data.

### Task 2: API Integration & Error Handling

- Fetch data from an external REST API using Python's `requests` library.
- Handle timeouts, connection errors and HTTP errors.
- Transform API data into structured documents.
- Provide fallback documents when the API request fails.
- Log errors and relevant information.

### Task 3: Prompt Engineering, RAG & AI Safety

Written answers are provided in `ANSWERS.md`.

Topics covered:

- System prompts and user prompt templates.
- Temperature and top_p.
- RAG document chunking and overlap.
- Prompt injection attacks.
- AI safety guardrails and access control.

## Project Structure

```text
ai-intern-assignment/
├── data/
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── requirements.txt
├── ANSWERS.md
└── README.md
```

## Requirements

- Python 3
- pip

## Installation

Clone the repository:

```bash
git clone https://github.com/Samir-pemi-magar/ai-intern-assignment.git
cd ai-intern-assignment
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Scripts

### Task 1

```bash
python task1_nlp_cleaner.py
```

### Task 2

```bash
python task2_api_client.py
```

## Author

Submitted as part of the AI Intern pre-hiring take-home assignment.
