import unittest
from unittest.mock import patch, MagicMock
from analyzer import analyze_job

class TestAnalyzer(unittest.TestCase):
    @patch('analyzer.OpenAI')
    def test_analyze_job_success(self, mock_openai):
        # Mock the OpenAI response
        mock_response = MagicMock()
        mock_response.choices[0].message.content = '''
        {
            "match_score": 85,
            "reasoning": "Good match based on skills.",
            "cover_letter": "Dear Hiring Manager..."
        }
        '''
        mock_openai.return_value.chat.completions.create.return_value = mock_response

        job_data = {"title": "Dev", "company": "Tech", "description": "Python needed"}
        user_profile = "I know Python"
        
        result = analyze_job(job_data, user_profile)
        
        self.assertEqual(result['match_score'], 85)
        self.assertEqual(result['reasoning'], "Good match based on skills.")
        self.assertIn("Dear Hiring Manager", result['cover_letter'])

if __name__ == '__main__':
    unittest.main()
