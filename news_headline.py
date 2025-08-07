import requests
from bs4 import BeautifulSoup
def is_valid_headline(text):
    text = text.strip()
    return (
        len(text) >= 20 and
        not any(block in text.lower() for block in ["click here", "watch", "advertisement"])
    )
def fetch_toi_headlines():
    url = "https://timesofindia.indiatimes.com/home/headlines"
    headers = {"User-Agent": "Mozilla/5.0"}  
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, "html.parser")

        headlines = []
        for li in soup.find_all("li"):
            a_tag = li.find("a")
            if a_tag and a_tag.text.strip():
                text = a_tag.text.strip()
                if is_valid_headline(text):
                    headlines.append(text)

        return headlines
    except Exception as e:
        print(f"Error fetching headlines: {e}")
        return []

def save_to_file(headlines):
    filename = "times_of_india_headlines.txt"
    with open(filename, "w", encoding="utf-8") as f:
        for i, headline in enumerate(headlines, 1):
            f.write(f"{i}. {headline}\n")
    return filename

def main():
    print("Scraping Times of India Top Headlines...\n")
    headlines = fetch_toi_headlines()

    if headlines:
        filename = save_to_file(headlines)
        print(f"{len(headlines)} headlines saved to '{filename}'")
    else:
        print("No valid headlines found.")

if __name__ == "__main__":
    main()
