from bs4 import BeautifulSoup
import requests

def scrape_website(url):
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:24.0) Gecko/20100101 Firefox/24.0'}
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Check for HTTP errors
        soup = BeautifulSoup(response.text, 'html.parser')
        print(soup.prettify())  # Print the formatted HTML content

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return []
    
if __name__ == "__main__":
    url = "https://liquipedia.net/leagueoflegends/LTA/2025/Split_2/South/Positioning_Phase"
    scrape_website(url)