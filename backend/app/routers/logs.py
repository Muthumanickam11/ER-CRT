"""
FastAPI router for log analysis endpoints.
Handles HTTP requests for error log analysis functionality.
"""

import logging
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import JSONResponse

from app.schemas.log_schema import LogRequest, LogResponse, ErrorResponse
from app.services.ai_service import ai_service
from app.services.mock_ai_service import mock_ai_service

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create router instance
router = APIRouter(prefix="/api/v1", tags=["logs"])


@router.get("/", response_model=dict)
async def health_check():
    """
    Health check endpoint to verify the backend is running.
    
    Returns:
        JSON response with status message
    """
    return {"message": "Backend is running", "status": "healthy"}


@router.post(
    "/analyze-log",
    response_model=LogResponse,
    status_code=status.HTTP_200_OK,
    summary="Analyze Error Log",
    description="Analyze an error log using AI and return explanation, fix, and category"
)
async def analyze_log(request: LogRequest):
    """
    Analyze an error log using AI service.
    
    Args:
        request: LogRequest containing the error log text
        
    Returns:
        LogResponse with analysis results
        
    Raises:
        HTTPException: If analysis fails or request is invalid
    """
    try:
        logger.info(f"Received log analysis request: {request.log[:100]}...")
        
        # Validate log text
        if not request.log or not request.log.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Log text cannot be empty"
            )
        
        # Call AI service for analysis
        try:
            analysis_result = await ai_service.analyze_log(request.log)
            
            # Create response
            response = LogResponse(
                raw_log=analysis_result["raw_log"],
                explanation=analysis_result["explanation"],
                fix=analysis_result["fix"],
                category=analysis_result["category"],
                confidence=analysis_result.get("confidence")
            )
            
            logger.info(f"Log analysis completed successfully for category: {response.category}")
            return response
            
        except Exception as ai_error:
            logger.warning(f"Real AI service failed, using mock service: {str(ai_error)}")
            try:
                # Fallback to mock AI service
                analysis_result = await mock_ai_service.analyze_log(request.log)
                
                # Create response
                response = LogResponse(
                    raw_log=analysis_result["raw_log"],
                    explanation=analysis_result["explanation"],
                    fix=analysis_result["fix"],
                    category=analysis_result["category"],
                    confidence=analysis_result.get("confidence")
                )
                
                logger.info(f"Mock log analysis completed for category: {response.category}")
                return response
                
            except Exception as mock_error:
                logger.error(f"Both AI services failed: {str(mock_error)}")
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail="AI service unavailable, please try again later"
                )
    
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Unexpected error in analyze_log: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error occurred"
        )


@router.get(
    "/test-ai",
    response_model=dict,
    summary="Test AI Service",
    description="Test the connection to the AI service"
)
async def test_ai_service():
    """
    Test the AI service connection.
    
    Returns:
        JSON response with test results
    """
    try:
        is_connected = ai_service.test_connection()
        
        if is_connected:
            return {
                "status": "success",
                "message": "AI service is connected and working",
                "ai_service_status": "healthy"
            }
        else:
            return {
                "status": "error",
                "message": "AI service connection failed",
                "ai_service_status": "unhealthy"
            }
    
    except Exception as e:
        logger.error(f"AI service test failed: {str(e)}")
        return {
            "status": "error",
            "message": f"AI service test failed: {str(e)}",
            "ai_service_status": "error"
        }
