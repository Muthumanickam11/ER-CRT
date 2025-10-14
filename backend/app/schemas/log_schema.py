"""
Pydantic schemas for log analysis API requests and responses.
Provides data validation and serialization for the error log analysis endpoints.
"""

from typing import Optional, Literal
from pydantic import BaseModel, Field, validator


class LogRequest(BaseModel):
    """Request schema for log analysis endpoint."""
    
    log: str = Field(
        ...,
        min_length=1,
        max_length=10000,
        description="The error log text to analyze",
        example="TypeError: Cannot read property 'length' of undefined at Object.<anonymous> (/app/src/components/UserList.js:15:23)"
    )
    
    @validator('log')
    def validate_log_not_empty(cls, v):
        """Ensure log is not just whitespace."""
        if not v.strip():
            raise ValueError('Log cannot be empty or just whitespace')
        return v.strip()


class LogResponse(BaseModel):
    """Response schema for log analysis endpoint."""
    
    raw_log: str = Field(
        ...,
        description="The original log text that was analyzed"
    )
    
    explanation: str = Field(
        ...,
        description="Plain-language explanation of what the error means",
        example="This is a JavaScript error that occurs when you try to access the 'length' property of a variable that is undefined or null."
    )
    
    fix: str = Field(
        ...,
        description="Suggested fix or solution for the error",
        example="Check if the variable is defined before accessing its properties. Add a null check: if (variable && variable.length) { ... }"
    )
    
    category: Literal[
        "Database", 
        "Network", 
        "Authentication", 
        "Configuration", 
        "Syntax", 
        "Runtime", 
        "Memory", 
        "File System",
        "API",
        "Security",
        "Performance",
        "Other"
    ] = Field(
        ...,
        description="Category classification of the error type"
    )
    
    confidence: Optional[float] = Field(
        None,
        ge=0.0,
        le=1.0,
        description="Confidence score of the analysis (0.0 to 1.0)"
    )


class HealthResponse(BaseModel):
    """Response schema for health check endpoint."""
    
    message: str = Field(
        ...,
        description="Health status message",
        example="Backend is running"
    )
    
    status: str = Field(
        ...,
        description="Service status",
        example="healthy"
    )


class ErrorResponse(BaseModel):
    """Response schema for error cases."""
    
    error: str = Field(
        ...,
        description="Error message",
        example="AI service unavailable, please try again later"
    )
    
    detail: Optional[str] = Field(
        None,
        description="Additional error details"
    )
