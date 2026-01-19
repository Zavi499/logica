"""
Pydantic schemas for request/response validation.
"""

from pydantic import BaseModel, Field
from typing import List, Optional


class AnalysisRequest(BaseModel):
    """Request model for sentence analysis."""

    text: str = Field(
        ...,
        min_length=1,
        max_length=10000,
        description="Italian text to analyze",
        examples=["Oggi è stata una giornata piuttosto impegnativa."]
    )


class GrammaticalElement(BaseModel):
    """A single grammatical element in the analysis."""

    text: str = Field(
        ...,
        description="The analyzed text fragment"
    )
    category: str = Field(
        ...,
        description="The grammatical category (e.g., SOGGETTO, PREDICATO VERBALE)"
    )
    description: str = Field(
        ...,
        description="Italian description of the grammatical category"
    )


class AnalysisResponse(BaseModel):
    """Response model for sentence analysis."""

    original_text: str = Field(
        ...,
        description="The original input text"
    )
    analysis: List[GrammaticalElement] = Field(
        ...,
        description="List of grammatical elements found in the text"
    )


class HealthResponse(BaseModel):
    """Health check response."""

    status: str = Field(default="healthy")
    version: str = Field(default="1.0.0")
    model_loaded: bool = Field(default=True)


class ErrorResponse(BaseModel):
    """Error response model."""

    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Detailed error information")


class GrammarCategoryInfo(BaseModel):
    """Information about a grammar category."""

    name: str = Field(..., description="Category name in Italian")
    description: str = Field(..., description="Description in Italian")


class GrammarCategoriesResponse(BaseModel):
    """Response containing all grammar categories."""

    categories: dict = Field(..., description="Dictionary of all grammar categories")
