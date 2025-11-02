"""
Web crawler for NPA website content ingestion
"""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import json
import time
import logging
from typing import Set, List, Dict
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NPAWebCrawler:
    """Crawler for NPA website"""
    
    def __init__(self, base_url: str = "https://nigerianports.gov.ng", max_pages: int = 50):
        """
        Initialize crawler
        
        Args:
            base_url: Base URL of NPA website
            max_pages: Maximum number of pages to crawl
        """
        self.base_url = base_url
        self.max_pages = max_pages
        self.visited_urls: Set[str] = set()
        self.scraped_data: List[Dict] = []
        self.domain = urlparse(base_url).netloc
    
    def is_valid_url(self, url: str) -> bool:
        """Check if URL is valid and within domain"""
        parsed = urlparse(url)
        return (
            parsed.netloc == self.domain and
            not url.endswith(('.pdf', '.jpg', '.png', '.gif', '.zip', '.doc', '.docx'))
        )
    
    def extract_text_content(self, soup: BeautifulSoup) -> str:
        """Extract main text content from page"""
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Get text
        text = soup.get_text(separator='\n', strip=True)
        
        # Clean up whitespace
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        text = '\n'.join(lines)
        
        return text
    
    def crawl_page(self, url: str) -> Dict:
        """
        Crawl a single page
        
        Args:
            url: URL to crawl
            
        Returns:
            Dictionary with page data
        """
        try:
            logger.info(f"Crawling: {url}")
            
            response = requests.get(url, timeout=10, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract metadata
            title = soup.find('title')
            title_text = title.get_text(strip=True) if title else "No Title"
            
            # Extract main content
            content = self.extract_text_content(soup)
            
            # Extract links for further crawling
            links = []
            for link in soup.find_all('a', href=True):
                absolute_url = urljoin(url, link['href'])
                if self.is_valid_url(absolute_url) and absolute_url not in self.visited_urls:
                    links.append(absolute_url)
            
            page_data = {
                "url": url,
                "title": title_text,
                "content": content,
                "links": links,
                "crawled_at": time.strftime("%Y-%m-%d %H:%M:%S")
            }
            
            return page_data
            
        except Exception as e:
            logger.error(f"Error crawling {url}: {str(e)}")
            return None
    
    def crawl(self, start_url: str = None):
        """
        Start crawling from base URL
        
        Args:
            start_url: Starting URL (defaults to base_url)
        """
        if start_url is None:
            start_url = self.base_url
        
        to_visit = [start_url]
        
        while to_visit and len(self.visited_urls) < self.max_pages:
            url = to_visit.pop(0)
            
            if url in self.visited_urls:
                continue
            
            self.visited_urls.add(url)
            
            page_data = self.crawl_page(url)
            
            if page_data:
                self.scraped_data.append(page_data)
                
                # Add new links to queue
                for link in page_data.get('links', []):
                    if link not in self.visited_urls and link not in to_visit:
                        to_visit.append(link)
            
            # Be respectful - add delay
            time.sleep(1)
        
        logger.info(f"Crawling complete. Scraped {len(self.scraped_data)} pages.")
    
    def save_to_json(self, output_path: str = "./data/scraped_data.json"):
        """
        Save scraped data to JSON file
        
        Args:
            output_path: Path to output JSON file
        """
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.scraped_data, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Saved {len(self.scraped_data)} pages to {output_path}")


def main():
    """Main function to run crawler"""
    # For demo purposes, we'll create sample data instead of crawling
    # In production, uncomment the crawler code
    
    logger.info("Creating sample NPA knowledge base...")
    
    sample_data = [
        {
            "url": "https://nigerianports.gov.ng/about",
            "title": "About Nigerian Ports Authority",
            "content": """Nigerian Ports Authority (NPA) is a federal government agency that governs and operates the ports of Nigeria. 
            
The Authority was established by the Ports Act of 1954 and commenced operations in 1955. NPA is responsible for:
- Port administration and management
- Provision of marine services
- Cargo handling operations
- Port security and safety
- Revenue collection

NPA operates major ports including:
- Lagos Port Complex (Apapa)
- Tin Can Island Port
- Port Harcourt Port
- Onne Port
- Calabar Port
- Warri Port
- Delta Ports

Our mission is to provide world-class port services that facilitate trade and economic development in Nigeria.""",
            "crawled_at": time.strftime("%Y-%m-%d %H:%M:%S")
        },
        {
            "url": "https://nigerianports.gov.ng/services/permits",
            "title": "Port Permits and Licenses",
            "content": """NPA issues various permits and licenses for port operations:

1. Cargo Handling Permit
Required for all cargo handling operations within Nigerian ports. Valid for 12 months.

2. Vessel Entry Permit
Required for all vessels entering Nigerian ports. Must be obtained 48 hours before arrival.

3. Port Access Pass
Required for personnel and vehicles accessing port facilities.

4. Stevedoring License
Required for stevedoring companies operating in Nigerian ports.

Application Process:
- Submit application online or at NPA offices
- Provide required documentation (company registration, insurance, etc.)
- Pay applicable fees
- Wait for approval (typically 5-7 business days)
- Collect permit from NPA office

Required Documents:
- Company registration certificate
- Tax clearance certificate
- Insurance certificate
- Vessel particulars (for vessel permits)
- Cargo manifest (for cargo permits)

For more information, contact NPA customer service or visit your nearest NPA office.""",
            "crawled_at": time.strftime("%Y-%m-%d %H:%M:%S")
        },
        {
            "url": "https://nigerianports.gov.ng/services/cargo",
            "title": "Cargo Handling Services",
            "content": """NPA provides comprehensive cargo handling services:

Types of Cargo:
- Containerized cargo
- Break bulk cargo
- Liquid bulk (petroleum products, chemicals)
- Dry bulk (grains, minerals)
- Roll-on/Roll-off (vehicles)

Services Include:
- Loading and unloading
- Storage and warehousing
- Cargo inspection
- Documentation
- Customs clearance facilitation

Cargo Handling Procedures:
1. Vessel arrival notification
2. Berth allocation
3. Cargo discharge/loading
4. Documentation and clearance
5. Cargo delivery

Standard Turnaround Time:
- Container vessels: 24-48 hours
- Bulk carriers: 3-5 days
- General cargo: 2-4 days

For cargo tracking and inquiries, use our online portal or contact the cargo operations department.""",
            "crawled_at": time.strftime("%Y-%m-%d %H:%M:%S")
        },
        {
            "url": "https://nigerianports.gov.ng/contact",
            "title": "Contact NPA",
            "content": """Contact Nigerian Ports Authority:

Head Office:
26-28 Marina, Lagos, Nigeria

Phone: +234-1-2715001, +234-1-2715002
Email: info@nigerianports.gov.ng
Website: www.nigerianports.gov.ng

Regional Offices:

Lagos Port Complex:
Phone: +234-1-5450101
Email: lagos@nigerianports.gov.ng

Port Harcourt:
Phone: +234-84-230101
Email: portharcourt@nigerianports.gov.ng

Customer Service Hours:
Monday - Friday: 8:00 AM - 5:00 PM
Saturday: 9:00 AM - 2:00 PM

Emergency Hotline: +234-800-PORTS-NG (24/7)

For permit applications, visit our online portal or any NPA office nationwide.""",
            "crawled_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
    ]
    
    # Save sample data
    output_path = "./data/scraped_data.json"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(sample_data, f, indent=2, ensure_ascii=False)
    
    logger.info(f"Created sample knowledge base with {len(sample_data)} pages at {output_path}")
    
    # Uncomment below to use real crawler:
    # crawler = NPAWebCrawler(max_pages=30)
    # crawler.crawl()
    # crawler.save_to_json(output_path)


if __name__ == "__main__":
    main()
