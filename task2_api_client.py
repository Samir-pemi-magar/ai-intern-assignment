import requests
import logging

API_URL = "https://jsonplaceholder.typicode.com/posts"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s"
)

def fetch_posts():
    """Fetch posts from the JSONPlaceholder API."""

    logging.info("Starting request to %s", API_URL)

    try:
        response = requests.get(API_URL, timeout=10)

        response.raise_for_status()

        posts = response.json()

        logging.info("Request succeeded (status %s), received %d posts.",
                     response.status_code, len(posts))

        return posts

    except requests.exceptions.Timeout:
        logging.error("The API request timed out.")

    except requests.exceptions.ConnectionError:
        logging.error("Could not connect to the API.")

    except requests.exceptions.HTTPError as error:
        logging.error("HTTP error occurred: %s", error)

    except requests.exceptions.RequestException as error:
        logging.error("Request failed: %s", error)

    except ValueError:
        logging.error("The API returned invalid JSON.")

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
        try:
            documents = transform_posts(posts)
            logging.info("Successfully transformed %d API posts.", len(documents))
        except (KeyError, TypeError) as error:
            logging.error("Unexpected API data format: %s", error)
            documents = get_fallback_documents()
            logging.warning("Using fallback documents.")
    else:
        documents = get_fallback_documents()
        logging.warning("Using fallback documents.")

    print("\nDocuments:")

    for document in documents:
        print(document)


if __name__ == "__main__":
    main()