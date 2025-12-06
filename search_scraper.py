from duckduckgo_search import DDGS
import time
import random
import logging

logger = logging.getLogger(__name__)

def scrape_via_search(site_name, keywords, location, limit=5):
    """
    Scrapes job links from DuckDuckGo using 'site:domain' query.
    """
    domain_map = {
        "naukri": "naukri.com",
        "indeed": "indeed.com", # Default, adjusted below
        "glassdoor": "glassdoor.com" # Default
    }
    
    # Adjust domains for India
    if "india" in location.lower():
        domain_map["indeed"] = "indeed.co.in"
        domain_map["glassdoor"] = "glassdoor.co.in"
    
    domain = domain_map.get(site_name.lower())
    if not domain:
        logger.warning(f"Unknown site for search scrape: {site_name}")
        return []

    # query = f'site:{domain} "{keywords}" "{location}" job'
    # Broader query to avoid strict site filtering issues
    query = f'{site_name} "{keywords}" "{location}" job'
    logger.info(f"DDG Query: {query}")
    
    jobs = []
    try:
        # max_results is the correct parameter for latest version
        # Adding timeout to avoid hanging
        # backend='html' or 'lite' might be better if 'api' (default) fails
        results = DDGS(timeout=20).text(query, max_results=limit, backend='lite')
        
        # DEBUG: Print raw results
        # print(f"DEBUG: Raw results for {site_name}: {results}")
        
        for result in results:
            # result is a dict with 'title', 'href', 'body'
            title = result.get('title', 'Job at ' + site_name)
            href = result.get('href')
            body = result.get('body', '')
            
            # Basic validation
            if not href:
                continue
            
            # Filter by site name in URL (relaxed check)
            if site_name.lower() not in href.lower():
                continue
                
            # Exclude non-job sites
            excluded_domains = ["reddit.com", "quora.com", "youtube.com", "facebook.com", "instagram.com", "twitter.com", "linkedin.com/pulse", "medium.com"]
            if any(ex in href.lower() for ex in excluded_domains):
                continue

            jobs.append({
                "site": site_name,
                "title": title,
                "company": site_name, # Placeholder
                "location": location,
                "job_url": href,
                "description": body 
            })
            
    except Exception as e:
        logger.error(f"Search Error for {site_name}: {e}")
        
    return jobs

if __name__ == "__main__":
    # Test
    logging.basicConfig(level=logging.INFO)
    results = scrape_via_search("naukri", "Python Developer", "India", 3)
    for job in results:
        print(f"[{job['site']}] {job['title']} - {job['job_url']}")
