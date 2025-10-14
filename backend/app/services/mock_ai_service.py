"""
Mock AI service for testing without OpenAI API key.
Provides sample responses for log analysis.
"""

import logging
from typing import Dict, Any
import random

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MockAIService:
    """Mock AI service for testing without OpenAI API."""
    
    def __init__(self):
        """Initialize the mock AI service."""
        self.model = "mock-gpt-3.5-turbo"
        logger.info("Mock AI Service initialized")
    
    async def analyze_log(self, log_text: str) -> Dict[str, Any]:
        """
        Mock analyze an error log.
        
        Args:
            log_text: The raw error log text to analyze
            
        Returns:
            Dictionary containing mock analysis results
        """
        try:
            logger.info(f"Mock analyzing log: {log_text[:100]}...")
            
            # Simple pattern matching for mock responses
            log_lower = log_text.lower()
            
            if "typeerror" in log_lower or "undefined" in log_lower:
                explanation = "This is a JavaScript TypeError that occurs when you try to access a property or method of a variable that is undefined or null."
                fix = "Add null/undefined checks before accessing properties. Use optional chaining (?.) or conditional checks like: if (variable && variable.property) { ... }"
                category = "Runtime"
                confidence = 0.9
                
            elif "connection" in log_lower or "database" in log_lower:
                explanation = "This appears to be a database connection error, indicating the application cannot connect to the database server."
                fix = "Check database server status, connection string, network connectivity, and ensure the database service is running."
                category = "Database"
                confidence = 0.85
                
            elif "syntax" in log_lower or "unexpected token" in log_lower:
                explanation = "This is a syntax error indicating invalid JavaScript/TypeScript code structure."
                fix = "Check for missing brackets, semicolons, or incorrect syntax. Use a linter or IDE to identify the exact syntax issue."
                category = "Syntax"
                confidence = 0.95
                
            elif "memory" in log_lower or "out of memory" in log_lower:
                explanation = "This is a memory error indicating the application has run out of available memory."
                fix = "Optimize memory usage, check for memory leaks, increase available memory, or implement memory management strategies."
                category = "Memory"
                confidence = 0.8
                
            elif "file" in log_lower or "not found" in log_lower:
                explanation = "This is a file system error indicating a file or directory cannot be found."
                fix = "Check if the file path is correct, ensure the file exists, and verify file permissions."
                category = "File System"
                confidence = 0.9
                
            elif "network" in log_lower or "timeout" in log_lower:
                explanation = "This appears to be a network-related error, possibly due to connection timeouts or network issues."
                fix = "Check network connectivity, increase timeout values, and verify the target server is accessible."
                category = "Network"
                confidence = 0.8
                
            else:
                explanation = "This appears to be a general application error that requires further investigation."
                fix = "Review the error context, check application logs, and consider common debugging approaches."
                category = "Other"
                confidence = 0.6
            
            result = {
                "raw_log": log_text,
                "explanation": explanation,
                "fix": fix,
                "category": category,
                "confidence": confidence
            }
            
            logger.info(f"Mock analysis completed for category: {result['category']}")
            return result
            
        except Exception as e:
            logger.error(f"Mock AI service error: {str(e)}")
            raise Exception(f"Mock AI service error: {str(e)}")
    
    def test_connection(self) -> bool:
        """
        Test the mock AI service connection.
        
        Returns:
            True (always works for mock service)
        """
        logger.info("Mock AI service connection test - always successful")
        return True


# Create global mock AI service instance
mock_ai_service = MockAIService()
