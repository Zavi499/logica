"""
FastAPI Application for Italian Analisi Logica
Provides REST API endpoints for Italian sentence grammatical analysis.
"""

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging

from .schemas import (
    AnalysisRequest,
    AnalysisResponse,
    HealthResponse,
    ErrorResponse,
    GrammarCategoriesResponse,
    GrammaticalElement
)
from .analyzer import get_analyzer, AnalisiLogicaAnalyzer
from .grammar_definitions import GRAMMAR_DEFINITIONS, COMBINED_CATEGORIES

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global analyzer instance
analyzer: AnalisiLogicaAnalyzer = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler for startup/shutdown."""
    global analyzer

    # Startup: Load the analyzer and NLP model
    logger.info("Loading Italian NLP model...")
    try:
        analyzer = get_analyzer()
        logger.info("Italian NLP model loaded successfully")
    except Exception as e:
        logger.error(f"Failed to load NLP model: {e}")
        raise

    yield

    # Shutdown: Cleanup if needed
    logger.info("Shutting down Analisi Logica API")


# Create FastAPI application
app = FastAPI(
    title="Analisi Logica API",
    description="""
    API per l'Analisi Logica di frasi italiane.

    Questa API analizza frasi in italiano e identifica:
    - Soggetto (esplicito e sottinteso)
    - Predicato verbale e nominale
    - Complementi (oggetto, di specificazione, di tempo, di luogo, ecc.)
    - Attributi e apposizioni
    - Congiunzioni

    ## Utilizzo

    Invia una frase italiana all'endpoint `/analyze` e riceverai
    l'analisi logica completa con la categorizzazione di ogni elemento.
    """,
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS for WordPress integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your WordPress domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get(
    "/",
    response_model=HealthResponse,
    summary="Root endpoint",
    description="Returns basic API information"
)
async def root():
    """Root endpoint returning API status."""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        model_loaded=analyzer is not None
    )


@app.get(
    "/health",
    response_model=HealthResponse,
    summary="Health check",
    description="Check if the API and NLP model are working correctly"
)
async def health_check():
    """Health check endpoint."""
    if analyzer is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="NLP model not loaded"
        )
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        model_loaded=True
    )


@app.post(
    "/analyze",
    response_model=AnalysisResponse,
    summary="Analyze Italian sentence",
    description="Perform Analisi Logica on an Italian sentence",
    responses={
        200: {
            "description": "Successful analysis",
            "model": AnalysisResponse
        },
        400: {
            "description": "Invalid input",
            "model": ErrorResponse
        },
        500: {
            "description": "Analysis error",
            "model": ErrorResponse
        }
    }
)
async def analyze_sentence(request: AnalysisRequest):
    """
    Analyze an Italian sentence and return its grammatical components.

    - **text**: The Italian sentence to analyze

    Returns the complete Analisi Logica with:
    - Subject (soggetto) - explicit and implied
    - Predicate (predicato) - verbal and nominal
    - Complements (complementi) - object, specification, time, place, etc.
    - Attributes (attributi) and appositions (apposizioni)
    - Conjunctions (congiunzioni)
    """
    if analyzer is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="NLP model not loaded"
        )

    try:
        # Perform analysis
        result = analyzer.analyze(request.text)

        # Convert to response model
        analysis_items = [
            GrammaticalElement(
                text=item["text"],
                category=item["category"],
                description=item["description"]
            )
            for item in result["analysis"]
        ]

        return AnalysisResponse(
            original_text=result["original_text"],
            analysis=analysis_items
        )

    except Exception as e:
        logger.error(f"Analysis error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Analysis failed: {str(e)}"
        )


@app.get(
    "/categories",
    response_model=GrammarCategoriesResponse,
    summary="Get grammar categories",
    description="Get all available grammar categories with their descriptions"
)
async def get_categories():
    """
    Get all available grammatical categories.

    Returns a dictionary of all categories used in Analisi Logica
    with their Italian descriptions.
    """
    all_categories = {}

    for key, value in GRAMMAR_DEFINITIONS.items():
        all_categories[key] = {
            "name": value["name"],
            "description": value["description"]
        }

    for key, value in COMBINED_CATEGORIES.items():
        all_categories[key] = {
            "name": value["name"],
            "description": value["description"]
        }

    return GrammarCategoriesResponse(categories=all_categories)


@app.post(
    "/analyze/batch",
    response_model=list[AnalysisResponse],
    summary="Analyze multiple sentences",
    description="Perform Analisi Logica on multiple Italian sentences"
)
async def analyze_batch(requests: list[AnalysisRequest]):
    """
    Analyze multiple Italian sentences in batch.

    - **requests**: List of sentences to analyze (max 10)

    Returns a list of analysis results in the same order as input.
    """
    if analyzer is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="NLP model not loaded"
        )

    if len(requests) > 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Maximum 10 sentences per batch"
        )

    results = []
    for req in requests:
        try:
            result = analyzer.analyze(req.text)
            analysis_items = [
                GrammaticalElement(
                    text=item["text"],
                    category=item["category"],
                    description=item["description"]
                )
                for item in result["analysis"]
            ]
            results.append(AnalysisResponse(
                original_text=result["original_text"],
                analysis=analysis_items
            ))
        except Exception as e:
            logger.error(f"Batch analysis error for '{req.text[:50]}...': {e}")
            # Add empty result for failed analysis
            results.append(AnalysisResponse(
                original_text=req.text,
                analysis=[]
            ))

    return results


# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Handle HTTP exceptions."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail}
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": "Internal server error", "detail": str(exc)}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
