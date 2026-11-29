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
│   ├── support_tickets.json
│   └── cleaned_tickets.json
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── requirements.txt
├── ANSWERS.md
└── README.md
```

## Requirements

- Python 3
- pip
- Internet connection (needed once to download NLTK data, and for the Task 2 API call)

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

On Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

**NLTK data:** Task 1 uses NLTK's stop-word list and tokenizer. The script downloads the required data (`stopwords` and `punkt_tab`) automatically on the first run, so no extra step is needed.

## Running the Scripts

### Task 1

```bash
python task1_nlp_cleaner.py
```

This prints ticket counts per category, the tokens for each ticket, and the top 5 keywords. It also saves the cleaned and tokenized tickets to `data/cleaned_tickets.json`.

### Task 2

```bash
python task2_api_client.py
```

This fetches 5 posts from JSONPlaceholder and prints them as structured documents. If the API cannot be reached, it logs a warning and prints 2 fallback documents instead.

## Assumptions and Challenges

### Assumptions

- Duplicate tickets are identified by `ticket_id`, and the first occurrence is kept.
- A ticket is invalid if its `query` is `null`, empty, or only whitespace.
- NLTK's English stop-word list is used instead of a small hand-written list.
- "Wi-Fi", "Wi Fi" and "WiFi" are all treated as the single keyword `wifi`.
- The script is run from the project root, so the `data/` paths resolve correctly.

### Challenges

- NLTK data is not installed by `pip`, so the script downloads it automatically. Without this, a fresh setup fails with a `LookupError`.
- The API can fail in several ways (timeout, no connection, HTTP error, invalid JSON, unexpected data), so each case is caught and logged, and the script falls back to mock documents instead of crashing.
- Keeping HTML tags like `<br>` out of both the cleaned query text and the keyword counts.

## Author

Submitted as part of the AI Intern pre-hiring take-home assignment.
