import json
import re
from pathlib import Path
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from collections import Counter

nltk.download("stopwords", quiet=True)
nltk.download("punkt_tab", quiet=True)  

DATA_FILE = Path("data/support_tickets.json")

STOP_WORDS = set(stopwords.words("english"))

def load_tickets():
    """Load support tickets from json file"""
    
    with DATA_FILE.open("r", encoding="utf-8") as file:
        tickets = json.load(file)
        
    return tickets

def clean_tickets(tickets):
    """Remove duplicate tickets and tickets with empty queries."""

    cleaned = []
    seen_ids = set()

    for ticket in tickets:
        ticket_id = ticket["ticket_id"]
        query = ticket.get("query")

        if query is None or not query.strip():
            continue

        if ticket_id in seen_ids:
            continue

        seen_ids.add(ticket_id)

        cleaned_ticket = ticket.copy()
        cleaned_ticket["query"] = re.sub(r"<[^>]+>", "", query).strip()
        cleaned.append(cleaned_ticket)

    return cleaned

def preprocess_text(text):
    """Clean and tokenize a support ticket query"""

    text = re.sub(r"<[^>]+>", "", text)

    text = text.lower()

    text = re.sub(r"\bwi[\s-]?fi\b", "wifi", text, flags=re.IGNORECASE)

    text = re.sub(r"[^a-z0-9\s]", " ", text)

    tokens = word_tokenize(text)

    tokens = [
        word for word in tokens
        if word not in STOP_WORDS
    ]

    return tokens

def analyze_tickets(tickets):
    """Count tickets belonging to each category"""
    
    categories = [
        ticket["category"]
        for ticket in tickets
    ]
    
    category_counts = Counter(categories)
    
    return category_counts

def find_top_keywords(tickets):
    """Find the five most frequent keywords across all tickets."""
    
    all_tokens = []
    
    for ticket in tickets:
        tokens = preprocess_text(ticket["query"])
        all_tokens.extend(tokens)
        
    keyword_counts = Counter(all_tokens)
    
    top_keywords = keyword_counts.most_common(5)
    
    return top_keywords

def save_cleaned_tickets(tickets):
    """Save cleaned tickets with their tokens to a JSON file"""
    
    output_file = Path("data/cleaned_tickets.json")
    
    processed_tickets = []
    
    for ticket in tickets:
        processed_ticket = ticket.copy()
        
        processed_ticket["query"] = re.sub(
            r"<[^>]+>", "", ticket["query"]
        ).strip()
        
        processed_ticket["tokens"] = preprocess_text(ticket["query"])
        
        processed_tickets.append(processed_ticket)
    
    with output_file.open("w", encoding="utf-8") as file:
        json.dump(processed_tickets,file, indent=4, ensure_ascii=False)
    
    print(f"\nCleaned tickets saved to {output_file}")

if __name__ == "__main__":
    tickets = load_tickets()
    cleaned_tickets = clean_tickets(tickets)

    category_counts = analyze_tickets(cleaned_tickets)

    print("\nTicket counts by category:")

    for category, count in category_counts.items():
        print(f"{category}: {count}")

    for ticket in cleaned_tickets:
        tokens = preprocess_text(ticket["query"])

        print(f'{ticket["ticket_id"]}: {tokens}')
    
    top_keywords = find_top_keywords(cleaned_tickets)

    print("\nTop 5 keywords:")

    for word, count in top_keywords:
        print(f"{word}: {count}")
    
    save_cleaned_tickets(cleaned_tickets)