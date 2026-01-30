from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import tempfile
from pathlib import Path

from analyzers.metadata_analyzer import MetadataAnalyzer
from analyzers.frequency_analyzer import FrequencyAnalyzer
from analyzers.ml_analyzer import MLAnalyzer
from models.credibility_scorer import CredibilityScorer

app = FastAPI(
    title="VeritasLens API",
    description="AI-powered media verification and deepfake detection",
    version="1.0.0"
)

# CORS middleware for Chrome extension
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your extension ID
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize analyzers
metadata_analyzer = MetadataAnalyzer()
frequency_analyzer = FrequencyAnalyzer()
ml_analyzer = MLAnalyzer()
credibility_scorer = CredibilityScorer()

# File size limits (in bytes) - 10MB for images, 50MB for videos
MAX_IMAGE_SIZE = 10 * 1024 * 1024
MAX_VIDEO_SIZE = 50 * 1024 * 1024


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "VeritasLens API",
        "version": "1.0.0"
    }


@app.post("/analyze/image")
async def analyze_image(file: UploadFile = File(...)):
    """
    Analyze an image for signs of AI manipulation
    
    Returns:
        - metadata_score: Level 1 analysis (EXIF/C2PA)
        - frequency_score: Level 2 analysis (DCT artifacts)
        - ml_score: Level 3 analysis (Deep learning)
        - final_score: Weighted credibility score (0-100)
        - heatmap: Grad-CAM visualization data
        - findings: Detailed analysis results
    """
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read file content
        content = await file.read()
        
        # Check file size
        if len(content) > MAX_IMAGE_SIZE:
            raise HTTPException(
                status_code=413, 
                detail=f"Image size exceeds {MAX_IMAGE_SIZE / (1024*1024):.1f}MB limit"
            )
        
        # Save to temporary file for processing
        with tempfile.NamedTemporaryFile(delete=False, suffix=Path(file.filename).suffix) as tmp_file:
            tmp_file.write(content)
            tmp_path = tmp_file.name
        
        try:
            # Level 1: Metadata Analysis
            metadata_result = await metadata_analyzer.analyze(tmp_path)
            
            # Level 2: Frequency Analysis
            frequency_result = await frequency_analyzer.analyze(tmp_path)
            
            # Level 3: ML Analysis with heatmap
            ml_result = await ml_analyzer.analyze(tmp_path)
            
            # Calculate final credibility score
            final_result = credibility_scorer.calculate_score(
                metadata_score=metadata_result["score"],
                frequency_score=frequency_result["score"],
                ml_score=ml_result["score"],
                weights={
                    "metadata": metadata_result.get("confidence", 0.3),
                    "frequency": 0.3,
                    "ml": 0.4
                }
            )
            
            # Compile response
            response = {
                "status": "success",
                "file_name": file.filename,
                "analysis": {
                    "metadata": metadata_result,
                    "frequency": frequency_result,
                    "ml": ml_result,
                },
                "final_score": final_result["score"],
                "trust_level": final_result["trust_level"],
                "heatmap": ml_result.get("heatmap"),
                "findings": final_result["findings"]
            }
            
            return JSONResponse(content=response)
            
        finally:
            # Clean up temporary file
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.post("/analyze/video")
async def analyze_video(file: UploadFile = File(...)):
    """
    Analyze a video for signs of deepfake manipulation
    (Phase 3 - To be implemented)
    """
    return JSONResponse(
        status_code=501,
        content={
            "status": "not_implemented",
            "message": "Video analysis will be available in Phase 3"
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
