from functools import wraps
from fastapi.exceptions import HTTPException
from fastapi import status
from sqlalchemy.exc import SQLAlchemyError

# Defining a error map
ERROR_MAP = {
    LookupError: status.HTTP_404_NOT_FOUND,
    PermissionError: status.HTTP_401_UNAUTHORIZED,
    SQLAlchemyError: status.HTTP_500_INTERNAL_SERVER_ERROR,
    ValueError: status.HTTP_429_TOO_MANY_REQUESTS,
}


# Decorator to handle exceptions
def handle_exceptions(func):
    """Decorator to handle exceptions"""

    @wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except LookupError as e:
            status_code = ERROR_MAP[type(e)]
            detail = str(e)
            raise HTTPException(status_code=status_code, detail=detail)

        except SQLAlchemyError as e:
            status_code = ERROR_MAP[type(e)]
            raise HTTPException(
                status_code=status_code,
                detail="Database error occured",
            )
        except ValueError as e:
            print("Value error occured")
            status_code = ERROR_MAP[type(e)]
            detail = e.args[0]
            raise HTTPException(status_code=status_code, detail=detail)

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e)
            )

    return wrapper
