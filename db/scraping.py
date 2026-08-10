import requests
from bs4 import BeautifulSoup
import html
import re

URLS = [
    "https://parhaatvitsit.fi/insinoorivitsit/",
    "https://parhaatvitsit.fi/lyhyet-vitsit/",
    "https://parhaatvitsit.fi/puujalkavitsit/",
    "https://parhaatvitsit.fi/kop-kop-vitsit/",
    "https://parhaatvitsit.fi/blondivitsit/",
    "https://parhaatvitsit.fi/iskavitsit/",
    "https://parhaatvitsit.fi/pitkat-vitsit/",
    "https://parhaatvitsit.fi/jouluvitsit/",
]

OUTPUT_FILE = "jokes.txt"


def clean_text(text):
    """Normalize whitespace."""
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def html_joke(title, paragraphs):
    """Convert one joke to an HTML fragment."""
    parts = [
        f"<h3>{html.escape(title)}</h3>"
    ]

    for paragraph in paragraphs:
        paragraph = clean_text(paragraph)

        if paragraph:
            parts.append(f"<p>{html.escape(paragraph)}</p>")

    return "".join(parts)


def extract_jokes(url):
    response = requests.get(
        url,
        headers={
            "User-Agent": "Mozilla/5.0"
        },
        timeout=30
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    jokes = []

    # The pages use H3 headings for individual joke titles.
    for heading in soup.find_all("h3"):
        title = clean_text(heading.get_text(" ", strip=True))

        if not title:
            continue

        paragraphs = []

        # Collect content until the next H3.
        for element in heading.find_all_next():
            if element.name == "h3":
                break

            if element.name == "p":
                text = clean_text(element.get_text(" ", strip=True))

                if text:
                    # Ignore explanatory/editorial text where possible.
                    if text.lower() not in {
                        "eikö vitsi auennut? show less",
                        "show less",
                    }:
                        paragraphs.append(text)

        if paragraphs:
            jokes.append(
                html_joke(title, paragraphs)
            )

    return jokes


def main():
    total = 0

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
        newline="\n"
    ) as output:

        for url in URLS:
            print(f"Processing: {url}")

            try:
                jokes = extract_jokes(url)

                for joke in jokes:
                    # IMPORTANT:
                    # one complete HTML joke per physical text-file row
                    output.write(joke.replace("\n", " ") + "\n")

                total += len(jokes)
                print(f"  Found {len(jokes)} jokes")

            except Exception as e:
                print(f"  ERROR: {e}")

    print()
    print(f"Finished. Total jokes: {total}")
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()