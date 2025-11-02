"""
Workflow handlers for permit applications and other processes
"""
from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import logging
import httpx
import uuid
from datetime import datetime

from app.models import (
    PermitApplication,
    PermitSubmissionRequest,
    PermitSubmissionResponse,
    PermitApplicationStatus
)
from app.config import settings
from app.session_manager import SessionManager

logger = logging.getLogger(__name__)
router = APIRouter()

# Session manager instance
session_manager = SessionManager()


@router.post("/permit", response_model=PermitSubmissionResponse)
async def submit_permit_application(request: PermitSubmissionRequest):
    """
    Submit a completed permit application to the ERP system
    """
    try:
        # Validate application data
        if not _validate_permit_application(request.application):
            raise HTTPException(
                status_code=400,
                detail="Incomplete permit application. Please provide all required fields."
            )
        
        # Generate application ID
        application_id = f"NPA-{datetime.utcnow().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"
        
        # Prepare data for ERP
        erp_payload = {
            "application_id": application_id,
            "applicant_name": request.application.applicant_name,
            "company_name": request.application.company_name,
            "email": request.application.email,
            "phone": request.application.phone,
            "cargo_type": request.application.cargo_type,
            "vessel_name": request.application.vessel_name,
            "expected_arrival_date": request.application.expected_arrival_date,
            "port_location": request.application.port_location,
            "additional_info": request.application.additional_info,
            "submitted_at": datetime.utcnow().isoformat(),
            "status": "pending_review"
        }
        
        # Send to ERP mock API
        erp_response = await _send_to_erp(erp_payload)
        
        # Update session workflow state
        session_manager.update_workflow_state(
            request.session_id,
            {
                "workflow_type": "permit_application",
                "status": "submitted",
                "application_id": application_id,
                "submitted_at": datetime.utcnow().isoformat()
            }
        )
        
        return PermitSubmissionResponse(
            success=True,
            application_id=application_id,
            message=f"Permit application submitted successfully! Your application ID is {application_id}. You will receive a confirmation email shortly.",
            erp_response=erp_response
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error submitting permit application: {str(e)}", exc_info=True)
        return PermitSubmissionResponse(
            success=False,
            message=f"Failed to submit application: {str(e)}"
        )


@router.get("/permit/status/{application_id}")
async def get_permit_status(application_id: str):
    """
    Get the status of a permit application
    """
    try:
        # Query ERP for status
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{settings.erp_api_url}/status/{application_id}",
                headers={"X-API-Key": settings.erp_api_key},
                timeout=10.0
            )
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                raise HTTPException(status_code=404, detail="Application not found")
            else:
                raise HTTPException(
                    status_code=response.status_code,
                    detail="Failed to retrieve application status"
                )
                
    except httpx.RequestError as e:
        logger.error(f"Error querying ERP: {str(e)}", exc_info=True)
        raise HTTPException(status_code=503, detail="ERP service unavailable")


async def _send_to_erp(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Send permit application to ERP mock API
    
    Args:
        payload: Application data
        
    Returns:
        ERP response data
    """
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                settings.erp_api_url,
                json=payload,
                headers={
                    "Content-Type": "application/json",
                    "X-API-Key": settings.erp_api_key
                },
                timeout=10.0
            )
            
            if response.status_code == 200:
                logger.info(f"Successfully sent application to ERP: {payload.get('application_id')}")
                return response.json()
            else:
                logger.error(f"ERP returned error: {response.status_code} - {response.text}")
                raise Exception(f"ERP API error: {response.status_code}")
                
    except httpx.RequestError as e:
        logger.error(f"Error connecting to ERP: {str(e)}", exc_info=True)
        raise Exception(f"Failed to connect to ERP: {str(e)}")


def _validate_permit_application(application: PermitApplication) -> bool:
    """
    Validate that all required fields are present
    
    Args:
        application: PermitApplication object
        
    Returns:
        True if valid, False otherwise
    """
    required_fields = [
        "applicant_name",
        "company_name",
        "email",
        "phone",
        "cargo_type",
        "vessel_name",
        "expected_arrival_date",
        "port_location"
    ]
    
    for field in required_fields:
        value = getattr(application, field, None)
        if not value or (isinstance(value, str) and not value.strip()):
            logger.warning(f"Missing required field: {field}")
            return False
    
    return True


@router.post("/permit/collect")
async def collect_permit_info(session_id: str, field: str, value: str):
    """
    Collect individual permit application fields during conversation
    """
    try:
        # Get current workflow state
        workflow_state = session_manager.get_workflow_state(session_id)
        
        if not workflow_state:
            workflow_state = {
                "workflow_type": "permit_application",
                "status": "collecting",
                "application": {}
            }
        
        # Update field
        if "application" not in workflow_state:
            workflow_state["application"] = {}
        
        workflow_state["application"][field] = value
        
        # Update session
        session_manager.update_workflow_state(session_id, workflow_state)
        
        return {
            "success": True,
            "field": field,
            "value": value,
            "application": workflow_state["application"]
        }
        
    except Exception as e:
        logger.error(f"Error collecting permit info: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))
