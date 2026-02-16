"""
Login Router - API Controller Layer
Converted from C# LoginController
"""
from fastapi import APIRouter, Header, HTTPException, Request
from typing import Optional
from urllib.parse import unquote
from app.services.login_service import LoginService, InboundService
from app.utils.logger import setup_logger, log_error
from app.models import ApiResponse, CreateUserRequest, LoginRequest, ChangePasswordRequest

logger = setup_logger()
router = APIRouter()


def custom_string_message(message: str) -> str:
    """
    Custom message formatter
    Can be customized based on requirements
    """
    return f"Error: {message}"


@router.post("/GETLOGIN")
async def get_login(payload: LoginRequest):
    try:
        if not all([payload.user_id, payload.password, payload.db_type]):
            raise HTTPException(
                status_code=400,
                detail="Missing required headers: USER_ID, PASSWORD, DB_TYPE"
            )

        # Call service layer
        login_service = LoginService()
        result = login_service.user_login(payload.user_id, payload.password, payload.db_type)

        return result

    except HTTPException:
        raise
    except Exception as ex:
        log_error(logger, "GETLOGIN", "get_login()", ex)
        raise HTTPException(status_code=500, detail=str(ex))


@router.post("/GetChangePass")
async def get_change_pass(
    payload: ChangePasswordRequest
):
    """
    Change password endpoint
    
    Body Parameters:
        - user_id: User ID
        - password: Current password
        - db_type: Database type (use 'UPDATEPASSWORD')
        - new_password: New password
        
    Returns:
        String result: 'Y' for success or error message
    """
    try:
      
       
        if not payload.user_id or not payload.password or not payload.db_type or not payload.new_password:
            raise HTTPException(
                status_code=400,
                detail="Missing required fields: user_id, password, db_type, new_password"
            )
        
        # Call service layer
        login_service = LoginService()
        result = login_service.user_change_pass(payload.user_id, payload.password, payload.db_type, payload.new_password)
        
        # Return the result string directly
        return {"result": result}
        
    except HTTPException:
        raise
    except Exception as ex:
        log_error(logger, "GetChangePass", "get_change_pass()", ex)
        raise HTTPException(status_code=500, detail=str(ex))


@router.post("/CREATE",response_model=ApiResponse)
async def create_user(
     payload: CreateUserRequest
):
    """
    Create user endpoint
    
    Body Parameters:
        - user_id: User ID
        - password: Password
        - username: Full name
        - email: Email address
        - phone: Phone number
        - department: Department
        
    Returns:
        Result message
    """
    try:
        # Validate required parameters
        if not all([payload.user_id, payload.password, payload.username, payload.email, payload.phone, payload.department]):
            raise HTTPException(
                status_code=400,
                detail="Missing required parameters: user_id, password, username, email, phone, department"
            )
        
        # Call service layer
        inbound_service = InboundService()
        result = inbound_service.create_user(
            payload.user_id,
            payload.password,
            payload.username,
            payload.email,
            payload.phone,
            payload.department
        )
        
        return ApiResponse(
            success=True,
            message="User created successfully",
            data={"result": result}
        )
        
    except HTTPException:
        raise
    except Exception as ex:
        log_error(logger, "CREATE", "create_user()", ex)
        raise HTTPException(status_code=500, detail=str(ex))
