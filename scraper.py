from jobspy import scrape_jobs
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def scrape_jobs_from_sites(keywords, location, sites=["linkedin"], limit=10, country_indeed='USA'):
    """
    Scrapes jobs from specified sites using python-jobspy.
    """
    logger.info(f"Starting scraper for keywords='{keywords}', location='{location}', sites={sites}, country={country_indeed}")
    
    all_jobs = pd.DataFrame()
    
    for site in sites:
        try:
            logger.info(f"Scraping {site}...")
            jobs = scrape_jobs(
                site_name=[site],
                search_term=keywords,
                location=location,
                results_wanted=limit,
                country_indeed=country_indeed
            )
            if not jobs.empty:
                all_jobs = pd.concat([all_jobs, jobs], ignore_index=True)
                logger.info(f"Found {len(jobs)} jobs on {site}")
        except Exception as e:
            logger.error(f"Error scraping {site}: {e}")
from jobspy import scrape_jobs
import pandas as pd
import logging
from search_scraper import scrape_via_search

logger = logging.getLogger(__name__)

def scrape_jobs_from_sites(keywords, location, sites=["linkedin"], limit=10, country_indeed='USA'):
    """
    Scrapes jobs from specified sites. 
    Uses python-jobspy for supported sites (LinkedIn, ZipRecruiter).
    Uses DuckDuckGo search for others (Naukri, Indeed, Glassdoor).
    """
    logger.info(f"Starting scraper for keywords='{keywords}', location='{location}', sites={sites}, country={country_indeed}")
    
    all_jobs = pd.DataFrame()
    
    # Define which sites are supported by jobspy directly
    # Note: Indeed is supported but often blocked, so we might want to force search for it too if it fails often.
    # For now, let's try jobspy for Indeed, and if it fails, maybe fallback? 
    # Or just use search for Naukri/Glassdoor.
    jobspy_sites = ["linkedin", "zip_recruiter"] 
    # Indeed is flaky in jobspy, let's use search for it to be safe as requested "alternative"
    # Or keep it in jobspy and let the user decide? 
    # The user asked for "alternative crawler for naukri and indeed".
    # So let's use search for Indeed too.
    
    search_sites = ["naukri", "glassdoor", "indeed"]
    
    # Split sites
    sites_for_jobspy = [s for s in sites if s in jobspy_sites]
    sites_for_search = [s for s in sites if s in search_sites]
    
    # 1. Scrape via JobSpy
    if sites_for_jobspy:
        try:
            logger.info(f"Scraping via JobSpy: {sites_for_jobspy}")
            jobs = scrape_jobs(
                site_name=sites_for_jobspy,
                search_term=keywords,
                location=location,
                results_wanted=limit,
                country_indeed=country_indeed
            )
            if not jobs.empty:
                all_jobs = pd.concat([all_jobs, jobs], ignore_index=True)
                logger.info(f"Found {len(jobs)} jobs via JobSpy")
        except Exception as e:
            logger.error(f"Error scraping via JobSpy: {e}")

    # 2. Scrape via Search (DDG)
    for site in sites_for_search:
        try:
            logger.info(f"Scraping via Search: {site}")
            search_results = scrape_via_search(site, keywords, location, limit)
            if search_results:
                search_df = pd.DataFrame(search_results)
                all_jobs = pd.concat([all_jobs, search_df], ignore_index=True)
                logger.info(f"Found {len(search_results)} jobs on {site} via Search")
        except Exception as e:
            logger.error(f"Error scraping {site} via Search: {e}")
            
    try:
        if all_jobs.empty:
            return []
        
        # Convert DataFrame to list of dicts
        return all_jobs.to_dict('records')
            
    except Exception as e:
        logger.error(f"Error processing job results: {e}")
        return []
