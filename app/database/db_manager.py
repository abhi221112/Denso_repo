"""
Database Manager - Handles SQL Server connections and query execution
Converted from C# DBManager class
"""
import pyodbc
from typing import List, Tuple, Any, Optional
import pandas as pd
from app.config.settings import settings
from app.utils.logger import setup_logger

logger = setup_logger()


class DBManager:
    """
    Database Manager class for SQL Server operations
    Mimics the C# DBManager functionality
    """
    
    def __init__(self):
        self.connection: Optional[pyodbc.Connection] = None
        self.cursor: Optional[pyodbc.Cursor] = None
        self.parameters: List[Tuple[str, Any]] = []
        
    def open(self):
        """Open database connection"""
        try:
            self.connection = pyodbc.connect(settings.DATABASE_URL)
            self.cursor = self.connection.cursor()
            logger.info("Database connection opened successfully")
        except Exception as ex:
            logger.error(f"Error opening database connection: {str(ex)}")
            raise
    
    def close(self):
        """Close database connection"""
        try:
            if self.cursor:
                self.cursor.close()
            if self.connection:
                self.connection.close()
            logger.info("Database connection closed")
        except Exception as ex:
            logger.error(f"Error closing database connection: {str(ex)}")
    
    def create_parameters(self, count: int):
        """Initialize parameter list"""
        self.parameters = []
    
    def add_parameters(self, index: int, param_name: str, param_value: Any):
        """Add parameter to the list"""
        self.parameters.append((param_name, param_value))
    
    def execute_data_set(self, command_type: str, procedure_name: str) -> pd.DataFrame:
        """
        Execute stored procedure and return DataFrame
        
        Args:
            command_type: Type of command (StoredProcedure or Text)
            procedure_name: Name of stored procedure
            
        Returns:
            pandas DataFrame with results
        """
        try:
            if command_type == "StoredProcedure":
                # Build parameter placeholders
                param_placeholders = ", ".join([f"{name}=?" for name, _ in self.parameters])
                query = f"EXEC {procedure_name} {param_placeholders}"
                param_values = [value for _, value in self.parameters]
                
                logger.info(f"Executing stored procedure: {procedure_name}")
                logger.debug(f"Parameters: {self.parameters}")
                
                # Execute query
                self.cursor.execute(query, param_values)
                
                # Check if there are results to fetch
                if self.cursor.description is None:
                    # No result set (e.g., UPDATE, INSERT operations)
                    self.parameters = []
                    return pd.DataFrame()  # Return empty DataFrame
                
                # Fetch results
                columns = [column[0] for column in self.cursor.description]
                rows = self.cursor.fetchall()
                
                # Convert to DataFrame
                df = pd.DataFrame.from_records(rows, columns=columns)
                
                # Clear parameters after execution
                self.parameters = []
                
                return df
            else:
                raise ValueError(f"Unsupported command type: {command_type}")
                
        except Exception as ex:
            logger.error(f"Error executing stored procedure: {str(ex)}")
            raise
    
    def execute_non_query(self, command_type: str, query: str) -> int:
        """
        Execute non-query command (INSERT, UPDATE, DELETE)
        
        Args:
            command_type: Type of command
            query: SQL query or stored procedure name
            
        Returns:
            Number of rows affected
        """
        try:
            if command_type == "StoredProcedure":
                param_placeholders = ", ".join([f"{name}=?" for name, _ in self.parameters])
                query = f"EXEC {query} {param_placeholders}"
                param_values = [value for _, value in self.parameters]
                
                self.cursor.execute(query, param_values)
            else:
                self.cursor.execute(query)
            
            self.connection.commit()
            rows_affected = self.cursor.rowcount
            
            # Clear parameters
            self.parameters = []
            
            return rows_affected
            
        except Exception as ex:
            self.connection.rollback()
            logger.error(f"Error executing non-query: {str(ex)}")
            raise


class DCommon:
    """
    Common database operations
    Base class similar to C# DCommon
    """
    
    @staticmethod
    def sql_db_provider() -> DBManager:
        """Returns a new instance of DBManager"""
        return DBManager()
    
    @staticmethod
    def dt_to_string(df: pd.DataFrame) -> str:
        """
        Convert DataFrame to string format
        Similar to C# DtToString
        """
        if df.empty:
            return ""
        return df.to_json(orient='records')
