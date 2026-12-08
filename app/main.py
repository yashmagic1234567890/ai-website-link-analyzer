
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl

from app.services.website_extractor import extract_website_content
from app.services.ai_analyzer import analyze_website


# Initialize FastAPI application
app = FastAPI(
    title="AI Website Link Analyzer",
    description="AI-powered website link analysis API",
    version="1.0.0"
)


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        # Local development
        "http://localhost:8080",
        "http://127.0.0.1:8080",
        "http://localhost:5173",
        "http://127.0.0.1:5173",

        # Lovable preview
        "https://id-preview--fa93cbe7-40a0-44ba-905d-e69f9507e163.lovable.app",

        # Vercel production
        "https://screenshot-precision-nine-gamma.vercel.app",

        # Vercel deployment domains
        "https://screenshot-precision-o2mm.vercel.app",
        "https://screenshot-precision-4e8e.vercel.app",
        "https://screenshot-precision-eqie4l47j-yash-2857.vercel.app",
        "https://screenshot-precision-d90v0rpwq-yash-2857.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request model
class LinkAnalysisRequest(BaseModel):
    url: HttpUrl


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "AI Website Link Analyzer API is running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Website link analysis endpoint
@app.post("/link-analysis")
async def link_analysis(request: LinkAnalysisRequest):
    try:
        # Extract website content
        website_data = await extract_website_content(
            str(request.url)
        )

        # Analyze website using Gemini
        analysis_result = analyze_website(website_data)

        # Return analysis results
        return {
            "success": True,
            "url": website_data["url"],
            "analysis": analysis_result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        print("ACTUAL ANALYSIS ERROR:", repr(error))

        raise HTTPException(
            status_code=502,
            detail="Website analysis failed. Please check the server logs."
        )
