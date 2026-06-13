import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import time

class LeadScraper:
    """A smart scraper to identify potential marketing leads from websites."""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

    def scrape_leads(self, url):
        """Scrapes basic info and identifies potential marketing gaps."""
        print(f"Analyzing: {url}")
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract basic metadata
            title = soup.title.string if soup.title else "No Title"
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            description = meta_desc['content'] if meta_desc else "No Description"
            
            # Simple AI-like logic to detect marketing pixels
            has_ga = 'google-analytics' in response.text.lower() or 'gtag' in response.text.lower()
            has_fb = 'fbevents' in response.text.lower()
            
            lead_data = {
                'url': url,
                'business_name': title.strip(),
                'description': description.strip(),
                'google_analytics': has_ga,
                'facebook_pixel': has_fb,
                'marketing_score': self._calculate_score(has_ga, has_fb)
            }
            return lead_data
        except Exception as e:
            print(f"Error scraping {url}: {e}")
            return None

    def _calculate_score(self, ga, fb):
        """Calculates a simple marketing maturity score."""
        score = 0
        if ga: score += 50
        if fb: score += 50
        return score

if __name__ == "__main__":
    # Sample run
    scraper = LeadScraper()
    test_urls = ["https://www.google.com", "https://www.python.org"]
    results = []
    
    for url in test_urls:
        data = scraper.scrape_leads(url)
        if data:
            results.append(data)
            
    df = pd.DataFrame(results)
    print("\nLead Analysis Results:")
    print(df)
    df.to_csv('data/leads_analysis.csv', index=False)
