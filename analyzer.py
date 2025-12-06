from openai import OpenAI
from config import Config
import logging

logger = logging.getLogger(__name__)

def analyze_job(job_data, user_profile, provider="openai"):
    """
    Analyzes a job posting using OpenAI or Perplexity to determine relevance and generate a cover letter.
    """
    if provider == "perplexity":
        if not Config.PERPLEXITY_API_KEY:
            return {"match_score": 0, "reasoning": "Perplexity API Key missing", "cover_letter": ""}
        client = OpenAI(api_key=Config.PERPLEXITY_API_KEY, base_url="https://api.perplexity.ai")
        model = "sonar-pro"
    elif provider == "groq":
        if not Config.GROQ_API_KEY:
            return {"match_score": 0, "reasoning": "Groq API Key missing", "cover_letter": ""}
        client = OpenAI(api_key=Config.GROQ_API_KEY, base_url="https://api.groq.com/openai/v1")
        model = "llama-3.3-70b-versatile"
    elif provider == "gemini":
        if not Config.GEMINI_API_KEY:
            return {"match_score": 0, "reasoning": "Gemini API Key missing", "cover_letter": ""}
        client = OpenAI(api_key=Config.GEMINI_API_KEY, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
        model = "gemini-1.5-flash"
    else:
        if not Config.OPENAI_API_KEY:
            return {"match_score": 0, "reasoning": "OpenAI API Key missing", "cover_letter": ""}
        client = OpenAI(api_key=Config.OPENAI_API_KEY)
        model = "gpt-4o-mini"
    
    job_description = job_data.get("description") or job_data.get("text") or "No description available"
    job_title = job_data.get("title", "Unknown Title")
    company = job_data.get("company") or job_data.get("companyName") or "Unknown Company"
    
    prompt = f"""
    You are a career assistant. 
    
    User Profile:
    {user_profile}
    
    Job Title: {job_title}
    Company: {company}
    Job Description:
    {job_description[:2000]} # Truncate to avoid token limits if necessary
    
    Task:
    1. Analyze if this job is a good match for the user (Score 0-100).
    2. Write a brief 1-paragraph explanation of why.
    3. Draft a short, professional cover letter tailored to this job.
    
    Output Format (JSON):
    {{
        "match_score": <int>,
        "reasoning": "<string>",
        "cover_letter": "<string>"
    }}
    """
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful career assistant. Output only valid JSON."},
                {"role": "user", "content": prompt}
            ],
            # Perplexity might not support response_format="json_object" perfectly in all models, 
            # but sonar-pro usually handles JSON instructions well.
            # We'll keep it for OpenAI and try for Perplexity, or remove if it fails.
            # For compatibility, let's remove strict response_format for Perplexity if needed, 
            # but standard OpenAI client usually sends it. 
            # Safest is to try/except or just rely on prompt for Perplexity if it errors.
            # For now, let's keep it simple.
        )
        
        content = response.choices[0].message.content
        
        # Clean up code blocks if Perplexity returns them
        if content.startswith("```json"):
            content = content[7:]
        if content.endswith("```"):
            content = content[:-3]
            
        import json
        return json.loads(content)
        
    except Exception as e:
        logger.error(f"Error analyzing job {job_title} with {provider}: {e}")
        return {
            "match_score": 0,
            "reasoning": f"Error during analysis: {e}",
            "cover_letter": ""
        }
