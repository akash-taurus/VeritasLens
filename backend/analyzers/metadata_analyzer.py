"""
Level 1 Analyzer: Metadata & Provenance Analysis
Checks EXIF data and digital signatures for AI-generation markers
"""
from PIL import Image
from PIL.ExifTags import TAGS
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


class MetadataAnalyzer:
    """Analyzes image metadata for signs of AI generation"""
    
    # Known AI generation software signatures
    AI_SOFTWARE_MARKERS = [
        "midjourney", "dall-e", "stable diffusion", "sd", "sdxl",
        "adobe firefly", "leonardo.ai", "openai", "runway",
        "synthesia", "ai-generated", "artificial intelligence"
    ]
    
    def __init__(self):
        self.name = "Metadata Analyzer"
        
    async def analyze(self, image_path: str) -> Dict[str, Any]:
        """
        Analyze image metadata for provenance markers
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Dictionary containing:
            - score: 0-100 (0 = likely AI, 100 = likely real)
            - confidence: How reliable this test is (0-1)
            - findings: List of discoveries
            - raw_metadata: Full EXIF data
        """
        try:
            image = Image.open(image_path)
            exif_data = image.getexif()
            
            findings = []
            score = 50  # Neutral starting point
            confidence = 0.0
            
            if not exif_data:
                findings.append("No EXIF data found (common in AI-generated images)")
                score = 30  # Suspicious but not definitive
                confidence = 0.3
            else:
                # Extract readable EXIF tags
                metadata = {}
                for tag_id, value in exif_data.items():
                    tag_name = TAGS.get(tag_id, tag_id)
                    metadata[tag_name] = str(value)
                
                # Check for AI software signatures
                software = metadata.get("Software", "").lower()
                artist = metadata.get("Artist", "").lower()
                description = metadata.get("ImageDescription", "").lower()
                user_comment = metadata.get("UserComment", "").lower()
                
                all_text = f"{software} {artist} {description} {user_comment}"
                
                ai_markers_found = [
                    marker for marker in self.AI_SOFTWARE_MARKERS 
                    if marker in all_text
                ]
                
                if ai_markers_found:
                    findings.append(f"AI generation markers found: {', '.join(ai_markers_found)}")
                    score = 10  # Very likely AI-generated
                    confidence = 0.9
                else:
                    # Check for camera metadata (strong indicator of real photo)
                    camera_indicators = ["Make", "Model", "LensModel", "ExposureTime", "FNumber"]
                    camera_data = [tag for tag in camera_indicators if tag in metadata]
                    
                    if len(camera_data) >= 3:
                        findings.append(f"Camera metadata present: {', '.join(camera_data)}")
                        score = 85  # Likely real photo
                        confidence = 0.7
                    else:
                        findings.append("Limited camera metadata")
                        score = 50  # Inconclusive
                        confidence = 0.4
                
                # Check for suspicious metadata patterns
                if "DateTimeOriginal" not in metadata and "DateTime" not in metadata:
                    findings.append("Missing timestamp metadata")
                    score -= 10
                    
                # Check GPS data (real photos often have location)
                if "GPSInfo" in metadata:
                    findings.append("GPS location data present")
                    score += 10
                    confidence += 0.1
                    
                raw_metadata = metadata
            
            # Ensure score stays in valid range
            score = max(0, min(100, score))
            confidence = max(0.0, min(1.0, confidence))
            
            return {
                "score": round(score, 2),
                "confidence": round(confidence, 2),
                "findings": findings,
                "raw_metadata": raw_metadata if exif_data else {},
                "analysis_level": "Level 1: Metadata"
            }
            
        except Exception as e:
            logger.error(f"Metadata analysis failed: {e}")
            return {
                "score": 50,
                "confidence": 0.0,
                "findings": [f"Analysis error: {str(e)}"],
                "raw_metadata": {},
                "analysis_level": "Level 1: Metadata"
            }
