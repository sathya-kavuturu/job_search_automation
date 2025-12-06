from flask import Flask, render_template, request, redirect, url_for
from config import Config
from scraper import scrape_jobs_from_sites
from analyzer import analyze_job
from utils import extract_text_from_pdf
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        # 1. Get Form Data
        keywords = request.form.get('keywords')
        location = request.form.get('location')
        country = request.form.get('country', 'USA')
        provider = request.form.get('provider', 'openai')
        sites = request.form.getlist('sites')
        resume_file = request.files.get('resume')
        
        if not keywords or not location or not resume_file:
            return "Missing required fields", 400
            
        if not sites:
            sites = ["linkedin"] # Default fallback
            
        # 2. Extract Text from PDF
        user_profile = extract_text_from_pdf(resume_file.stream)
        if user_profile.startswith("Error"):
            return f"Failed to read resume: {user_profile}", 400
            
        # 3. Scrape Jobs
        jobs = scrape_jobs_from_sites(keywords, location, sites=sites, limit=5, country_indeed=country)
        
        processed_jobs = []
        
        # 4. Analyze Jobs
        for job in jobs:
            analysis = analyze_job(job, user_profile, provider=provider)
            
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
            
        return render_template('results.html', jobs=processed_jobs)
        
    except Exception as e:
        logger.error(f"Error processing request: {e}")
        return f"An error occurred: {e}", 500

if __name__ == '__main__':
    Config.validate()
    app.run(debug=True)
