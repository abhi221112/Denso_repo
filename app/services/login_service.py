"""
Login Service - Business Logic Layer
Converted from C# DL_LOGIN class
"""
from app.database.db_manager import DBManager, DCommon
from app.utils.logger import setup_logger
from app.models import ApiResponse, CreateUserRequest
from typing import Optional

logger = setup_logger()


class LoginService(DCommon):
    """
    Login Service class - handles all login-related business logic
    Converted from DL_LOGIN
    """
    
    def __init__(self):
        self.db_manager: DBManager = self.sql_db_provider()
    
    def user_login(self, login_id: str, password: str, db_type: str) -> dict:
        """
        Authenticate user and return user details
        
        Args:
            login_id: User ID
            password: User password
            db_type: Database type
            
        Returns:
            Dictionary with user details or error message
        """
        try:
            self.db_manager.open()
            self.db_manager.create_parameters(3)
            self.db_manager.add_parameters(0, "@Type", db_type)
            self.db_manager.add_parameters(1, "@UserID", login_id)
            self.db_manager.add_parameters(2, "@Password", password)
            
            # Execute stored procedure
            df = self.db_manager.execute_data_set("StoredProcedure", "PRC_UserSupplier_EndUser")
            
            if df is not None and not df.empty and len(df) > 0:
                # Convert first row to dictionary
                row = df.iloc[0]
                result = {
                    "SupplierCode": str(row['SupplierCode']),
                    "SupplierPlantCode": str(row['SupplierPlantCode']),
                    "PackingStation": str(row['PackingStation']),
                    "UserID": str(row['UserID']),
                    "USERNAME": str(row['USERNAME']),
                    "PASSWORD": str(row['PASSWORD']),
                    "EmailId": str(row['EmailId']),
                    "GroupID": int(row['GroupID']),
                    "GroupName": str(row['GroupName']),
                    "CreatedBy": str(row['CreatedBy']),
                    "CreatedOn": str(row['CreatedOn'])
                }
            else:
                result = {"error": "INVALID USER ID OR PASSWORD"}
                
        except Exception as ex:
            logger.error(f"Error in user_login: {str(ex)}")
            raise
        finally:
            self.db_manager.close()
        
        return result
    
    def user_change_pass(
        self, 
        login_id: str, 
        password: str, 
        db_type: str, 
        new_password: str
    ) -> str:
       
        result = ""
        try:
            self.db_manager.open()
            self.db_manager.create_parameters(4)
            self.db_manager.add_parameters(0, "@Type", db_type)
            self.db_manager.add_parameters(1, "@UserID", login_id)
            self.db_manager.add_parameters(2, "@Password", password)
            self.db_manager.add_parameters(3, "@NewPassword", new_password)
            
            # Execute stored procedure
            df = self.db_manager.execute_data_set("StoredProcedure", "PRC_UserSupplier_EndUser")
            print('DataFrame from user_change_pass:', df)  # Debugging line
            if df is not None and not df.empty and len(df) > 0:
                # Return the RESULT value directly (either 'Y' or error message)
               
                result = df.iloc[0][0] 
                print('Result from stored procedure:', result)  # Debugging line
            else:
                result = "INVALID USER ID OR PASSWORD"
                
        except Exception as ex:
            logger.error(f"Error in user_change_pass: {str(ex)}")
            raise
        finally:
            self.db_manager.close()
        
        return result


class InboundService(DCommon):
    """
    Inbound Service - handles user creation
    Converted from DL_INBOUND
    """
    
    def __init__(self):
        self.db_manager: DBManager = self.sql_db_provider()
    
    def create_user(
        self,
        user_id: str,
        password: str,
        username: str,
        email: str,
        phone: str,
        department: str
    ) -> str:
        """
        Create new user
        
        Args:
            user_id: User ID
            password: Password
            username: Full name
            email: Email address
            phone: Phone number
            department: Department
            
        Returns:
            Result message
        """
        result = ""
        try:
            self.db_manager.open()
            self.db_manager.create_parameters(6)
            self.db_manager.add_parameters(0, "@USER_ID", user_id)
            self.db_manager.add_parameters(1, "@PASSWORD", password)
            self.db_manager.add_parameters(2, "@USERNAME", username)
            self.db_manager.add_parameters(3, "@EMAIL", email)
            self.db_manager.add_parameters(4, "@PHONE", phone)
            self.db_manager.add_parameters(5, "@DEPARTMENT", department)
            
            # Execute stored procedure (you need to specify the correct SP name)
            df = self.db_manager.execute_data_set("StoredProcedure", "USP_PROCESS")
            
            if df is not None and not df.empty and len(df) > 0:
                result = df.iloc[0][0]  # Get first column value from result
            else:
                result = "Failed to create user"
           
        except Exception as ex:
            logger.error(f"Error in create_user: {str(ex)}")
            raise
        finally:
            self.db_manager.close()
        
        return result
