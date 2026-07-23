from pydantic import BaseModel


class ErrorBody(BaseModel):
    code: str
    message: str
    details: str | None = None


class ErrorResponse(BaseModel):
    error: ErrorBody
