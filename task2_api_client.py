import requests
import logging

API_URL = "https://jsonplaceholder.typicode.com/posts"

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def fetch_posts():
    """Fetch posts from the JSONPlaceholder API."""

    try:
        response = requests.get(API_URL, timeout=10)

        response.raise_for_status()

        posts = response.json()

        return posts

    except requests.exceptions.Timeout:
        logging.error("The API request timed out.")

    except requests.exceptions.ConnectionError:
        logging.error("Could not connect to the API.")

    except requests.exceptions.HTTPError as error:
        logging.error("HTTP error occurred: %s", error)

    return None

def transform_posts(posts):
    """Transform API posts into our document format."""

    documents = []

    for post in posts[:5]:
        document = {
            "doc_id": post["id"],
            "title": post["title"].strip(),
            "content": post["body"].replace("\n", " ").strip(),
            "word_count": len(post["body"].split())
        }

        documents.append(document)

    return documents

def get_fallback_documents():
    """Return mock documents when the API request fails."""

    return [
        {
            "doc_id": 101,
            "title": "Fallback Document One",
            "content": "This is a mock document used when the API is unavailable.",
            "word_count": 11
        },
        {
            "doc_id": 102,
            "title": "Fallback Document Two",
            "content": "This is another mock document for fallback purposes.",
            "word_count": 8
        }
    ]
    
def main():
    """Run the API client workflow."""

    posts = fetch_posts()

    if posts is not None:
        documents = transform_posts(posts)
        logging.info("Successfully transformed %d API posts.", len(documents))
    else:
        documents = get_fallback_documents()
        logging.warning("Using fallback documents.")

    print("\nDocuments:")

    for document in documents:
        print(document)


if __name__ == "__main__":
    main()