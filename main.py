import logging
import pandas as pd
from config import Config
from scraper import scrape_jobs_from_linkedin
from analyzer import analyze_job

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def load_user_profile(filepath="user_profile.txt"):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        logger.warning(f"User profile not found at {filepath}. Using empty profile.")
        return ""

def main():
    try:
        Config.validate()
    except ValueError as e:
        logger.error(f"Configuration Error: {e}")
        return

    user_profile = load_user_profile()
    
    # Search parameters - could be moved to config or CLI args
    keywords = "Python Developer"
    location = "Remote"
    
    # 1. Scrape Jobs
    jobs = scrape_jobs_from_linkedin(keywords, location, limit=5)
    
    if not jobs:
        logger.info("No jobs found. Exiting.")
        return

    processed_jobs = []
    
    # 2. Analyze Jobs
    logger.info("Analyzing jobs...")
    for job in jobs:
        analysis = analyze_job(job, user_profile)
        
        # Combine job data with analysis
        job_summary = {
            "title": job.get("title"),
            "company": job.get("company"),
            "url": job.get("job_url"),
            "location": job.get("location"),
            "match_score": analysis.get("match_score"),
            "reasoning": analysis.get("reasoning"),
            "cover_letter": analysis.get("cover_letter")
        }
        processed_jobs.append(job_summary)
        
    # 3. Save Results
    df = pd.DataFrame(processed_jobs)
    df.to_csv(Config.OUTPUT_FILE, index=False)
    logger.info(f"Results saved to {Config.OUTPUT_FILE}")

if __name__ == "__main__":
    main()
