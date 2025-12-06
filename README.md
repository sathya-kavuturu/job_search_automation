# Job Search Automation & AI Analyzer

A powerful, automated tool to scrape job listings from multiple platforms (LinkedIn, Indeed, Glassdoor, Naukri, ZipRecruiter) and analyze them using advanced AI models (OpenAI, Perplexity, Groq, Gemini) to find the best match for your resume.

## Features

*   **Multi-Platform Scraping**:
    *   **LinkedIn**: Direct scraping via `python-jobspy`.
    *   **Indeed, Glassdoor, Naukri**: Robust "Search Scraper" fallback using DuckDuckGo to bypass strict blocking and 403 errors.
    *   **ZipRecruiter**: Supported via `python-jobspy`.
*   **AI-Powered Analysis**:
    *   Extracts key skills, experience, and requirements from job descriptions.
    *   Compares them against your uploaded PDF resume.
    *   Generates a **Match Score (0-100%)**.
    *   Drafts a personalized **Cover Letter**.
*   **Multiple AI Providers**:
    *   **OpenAI**: GPT-4o-mini
    *   **Perplexity**: Sonar Pro (Real-time web search capabilities)
    *   **Groq**: Llama 3.3 70B (Ultra-fast inference)
    *   **Gemini**: Flash 1.5
*   **User-Friendly Web UI**:
    *   Simple Flask-based interface.
    *   Upload PDF resumes directly.
    *   Select specific job portals and target countries (USA, India, UK, Canada).

## Prerequisites

*   **Python 3.10+**
*   **uv** (Fast Python package installer and resolver) - *Optional but recommended*

## Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd job_search_automation
    ```

2.  **Install dependencies**:
    Using `uv` (Recommended):
    ```bash
    uv pip install -r requirements.txt
    ```
    Or using standard `pip`:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up Environment Variables**:
    Create a `.env` file in the root directory and add your API keys. You only need the keys for the providers you intend to use.
    ```env
    # At least one is required
    OPENAI_API_KEY=your_openai_key
    PERPLEXITY_API_KEY=your_perplexity_key
    GROQ_API_KEY=your_groq_key
    GEMINI_API_KEY=your_gemini_key
    ```

## Usage

1.  **Start the Application**:
    ```bash
    uv run app.py
    # OR
    python app.py
    ```

2.  **Access the UI**:
    Open your browser and navigate to `http://127.0.0.1:5000`.

3.  **Search for Jobs**:
    *   Enter **Job Keywords** (e.g., "Python Developer").
    *   Enter **Location** (e.g., "Remote" or "Bangalore").
    *   Select **Country** (Important for Indeed/Glassdoor scraping).
    *   Choose **Job Portals** (All selected by default).
    *   Select your preferred **AI Provider**.
    *   Upload your **Resume (PDF)**.
    *   Click **Find Jobs**.

4.  **View Results**:
    The app will scrape jobs, analyze them against your resume, and display a table with Match Scores, Missing Skills, and generated Cover Letters.

## Troubleshooting

*   **"No jobs found"**:
    *   Try broadening your search keywords.
    *   Ensure the correct "Country" is selected for the location.
    *   Some sites might be temporarily blocking requests; the app uses a resilient fallback, but it's not 100% foolproof.
*   **"403 Forbidden" on Indeed**:
    *   The app automatically switches to the "Search Scraper" (DuckDuckGo) method for Indeed to avoid this. Ensure you are using the latest version of the code.
*   **AI Error**:
    *   Check your API keys in the `.env` file.
    *   Ensure you have credits/quota for the selected provider.

## License

MIT License
