"""Provide common FastAPI functionality for calculation services."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

from company_utils.formatting import make_operation_summary


class CalculationRequest(BaseModel):
    """Define the input numbers for a calculation request."""

    a: float = Field(..., description="First number", allow_inf_nan=False)
    b: float = Field(..., description="Second number", allow_inf_nan=False)


class CalculationResponse(BaseModel):
    """Define the response structure for a calculation."""

    service: str
    operation: str
    a: float
    b: float
    result: float
    summary: str


def build_app(service_name: str, operation: str, calculate):
    """Create and configure a FastAPI application for a calculation service."""
    app = FastAPI(title=service_name, version="1.0.0")

    @app.get("/health")
    def health():
        """Return the health status of the calculation service."""
        return {"status": "ok", "service": service_name}

    @app.post("/calculate", response_model=CalculationResponse)
    def calculate_endpoint(payload: CalculationRequest):
        """Calculate the requested operation and return its result."""
        result = calculate(payload.a, payload.b)

        return CalculationResponse(
            service=service_name,
            operation=operation,
            a=payload.a,
            b=payload.b,
            result=result,
            summary=make_operation_summary(
                operation, payload.a, payload.b, result
            ),
        )

    return app
