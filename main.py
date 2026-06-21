import requests
import os
from dotenv import load_dotenv


# Load environment variables
load_dotenv()
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise EnvironmentError("API_KEY not found in .env")


def get_news(keyword):

    url = "https://newsapi.org/v2/everything"

    try:
        response = requests.get(
            url,
            params={
                "q": keyword,
                "apiKey": API_KEY,
                "pageSize": 5
            },
            timeout=5
        )

        response.raise_for_status()

        data = response.json()

        if data["status"] != "ok":
            print("Failed to fetch news")
            return None

        return data["articles"]

    except requests.RequestException as e:
        print(f"\nRequest Error: {e}")
        return None


def display_news(articles):

    if not articles:
        print("\nNo articles found")
        return

    print("\n" + "=" * 60)
    print("LATEST NEWS")
    print("=" * 60)

    for i, article in enumerate(articles, start=1):

        print(f"\n{i}. {article['title']}")
        print(f"Source: {article['source']['name']}")
        print(f"Published: {article['publishedAt']}")
        print(f"URL: {article['url']}")

        print("-" * 60)


def main():

    keyword = input("Search topic: ").strip()

    if not keyword:
        print("Keyword cannot be empty")
        return

    articles = get_news(keyword)

    if articles:
        display_news(articles)


if __name__ == "__main__":
    main()