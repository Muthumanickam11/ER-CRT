"""
AI service for analyzing error logs using OpenAI GPT.
Handles the communication with OpenAI API and processes log analysis requests.
"""

import json
import logging
from typing import Dict, Any, Optional
from openai import OpenAI
from app.config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AIService:
    """Service class for AI-powered log analysis."""
    
    def __init__(self):
        """Initialize the AI service with OpenAI client."""
        self.client = None
        self.model = "gpt-3.5-turbo"
        
        # Try to initialize OpenAI client, but don't fail if API key is missing
        try:
            settings.validate_required_settings()
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
            logger.info("OpenAI client initialized successfully")
        except ValueError as e:
            logger.warning(f"OpenAI API key not configured: {e}")
            self.client = None
    
    def _build_analysis_prompt(self, log_text: str) -> str:
        """
        Build the prompt for GPT to analyze the error log.
        
        Args:
            log_text: The raw error log text
            
        Returns:
            Formatted prompt string for GPT
        """
        prompt = f"""You are a helpful assistant for developers. Analyze the following error log and provide a structured response.

Error Log:
{log_text}

Please provide your analysis in the following JSON format:
{{
    "explanation": "Explain the error in simple, plain language that a developer can understand",
    "fix": "Provide a specific, actionable fix or solution for this error",
    "category": "Classify the error into one of these categories: Database, Network, Authentication, Configuration, Syntax, Runtime, Memory, File System, API, Security, Performance, or Other",
    "confidence": "Provide a confidence score between 0.0 and 1.0 for your analysis"
}}

Guidelines:
- Keep explanations clear and concise
- Provide practical, actionable fixes
- Choose the most appropriate category
- Be honest about your confidence level
- Focus on the root cause of the error
- If the log is unclear or incomplete, mention this in your explanation

Respond ONLY with valid JSON, no additional text."""
        
        return prompt
    
    async def analyze_log(self, log_text: str) -> Dict[str, Any]:
        """
        Analyze an error log using OpenAI GPT.
        
        Args:
            log_text: The raw error log text to analyze
            
        Returns:
            Dictionary containing analysis results
            
        Raises:
            Exception: If AI service fails or returns invalid response
        """
        try:
            logger.info(f"Analyzing log: {log_text[:100]}...")
            
            # Check if OpenAI client is available
            if not self.client:
                raise Exception("OpenAI API key not configured")
            
            # Build the prompt
            prompt = self._build_analysis_prompt(log_text)
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert software developer and debugging assistant. You analyze error logs and provide clear explanations and solutions."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=500,
                temperature=0.3,
                timeout=30
            )
            
            # Extract the response content
            ai_response = response.choices[0].message.content.strip()
            logger.info(f"AI Response: {ai_response[:200]}...")
            
            # Parse JSON response
            try:
                analysis_data = json.loads(ai_response)
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse AI response as JSON: {e}")
                # Fallback response if JSON parsing fails
                analysis_data = {
                    "explanation": "Unable to parse AI response. The error log appears to be complex or unclear.",
                    "fix": "Please review the error log manually and check for common issues in your code.",
                    "category": "Other",
                    "confidence": 0.3
                }
            
            # Validate and structure the response
            result = {
                "raw_log": log_text,
                "explanation": analysis_data.get("explanation", "No explanation provided"),
                "fix": analysis_data.get("fix", "No fix suggested"),
                "category": analysis_data.get("category", "Other"),
                "confidence": float(analysis_data.get("confidence", 0.5))
            }
            
            # Validate category
            valid_categories = [
                "Database", "Network", "Authentication", "Configuration", 
                "Syntax", "Runtime", "Memory", "File System", "API", 
                "Security", "Performance", "Other"
            ]
            if result["category"] not in valid_categories:
                result["category"] = "Other"
            
            logger.info(f"Analysis completed successfully for category: {result['category']}")
            return result
            
        except Exception as e:
            logger.error(f"AI service error: {str(e)}")
            raise Exception(f"AI service unavailable: {str(e)}")
    
    def test_connection(self) -> bool:
        """
        Test the connection to OpenAI API.
        
        Returns:
            True if connection is successful, False otherwise
        """
        if not self.client:
            logger.warning("OpenAI client not initialized - API key not configured")
            return False
            
        try:
            # Simple test call
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=5,
                timeout=10
            )
            return True
        except Exception as e:
            logger.error(f"OpenAI connection test failed: {str(e)}")
            return False


# Create global AI service instance
ai_service = AIService()
