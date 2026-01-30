"""
Level 3 Analyzer: Deep Learning Inference
Uses pre-trained deepfake detection models with explainability
"""
import torch
import torch.nn.functional as F
from transformers import AutoImageProcessor, AutoModelForImageClassification
from PIL import Image
import numpy as np
from typing import Dict, Any, Optional
import logging
import os

logger = logging.getLogger(__name__)


class MLAnalyzer:
    """Deep learning-based deepfake detection using pre-trained models"""
    
    def __init__(self, use_pretrained: bool = True):
        """
        Initialize ML analyzer
        
        Args:
            use_pretrained: If True, use Hugging Face model. If False, use statistical analysis.
        """
        self.name = "ML Analyzer"
        self.use_pretrained = use_pretrained
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        
        # Model and processor
        self.model = None
        self.processor = None
        
        # Try to load pre-trained model
        if use_pretrained:
            try:
                logger.info("Loading pre-trained deepfake detection model...")
                model_name = "dima806/deepfake_vs_real_image_detection"
                
                # Load processor and model
                self.processor = AutoImageProcessor.from_pretrained(model_name)
                self.model = AutoModelForImageClassification.from_pretrained(model_name)
                self.model.to(self.device)
                self.model.eval()
                
                logger.info(f"✅ Pre-trained model loaded successfully on {self.device}")
                logger.info(f"   Model: {model_name}")
                logger.info(f"   Trained on: 70k real + 70k AI-generated images")
                
            except Exception as e:
                logger.warning(f"Failed to load pre-trained model: {e}")
                logger.warning("Falling back to statistical analysis")
                self.use_pretrained = False
                self.model = None
                self.processor = None
        
        if not self.use_pretrained:
            logger.info(f"ML Analyzer initialized with statistical analysis on {self.device}")
    
    async def analyze(self, image_path: str) -> Dict[str, Any]:
        """
        Analyze image using deep learning model or statistical analysis
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Dictionary containing:
            - score: 0-100 (0 = likely AI, 100 = likely real)
            - confidence: Model confidence (0-1)
            - findings: List of discoveries
            - heatmap: Grad-CAM visualization (optional)
        """
        try:
            # Load image
            image = Image.open(image_path).convert("RGB")
            
            # Use pre-trained model if available
            if self.use_pretrained and self.model is not None:
                score, confidence, findings = await self._pretrained_analysis(image)
            else:
                # Fallback to statistical analysis
                score, confidence, findings = await self._statistical_analysis(image)
            
            # Heatmap generation (Phase 2.5 - placeholder for now)
            heatmap = None
            
            return {
                "score": round(score, 2),
                "confidence": round(confidence, 2),
                "findings": findings,
                "heatmap": heatmap,
                "analysis_level": "Level 3: ML",
                "model": "Pre-trained DL Model" if self.use_pretrained else "Statistical Analysis"
            }
            
        except Exception as e:
            logger.error(f"ML analysis failed: {e}")
            return {
                "score": 50,
                "confidence": 0.0,
                "findings": [f"Analysis error: {str(e)}"],
                "heatmap": None,
                "analysis_level": "Level 3: ML",
                "model": "Error"
            }
    
    async def _pretrained_analysis(self, image: Image.Image) -> tuple:
        """
        Phase 2: Pre-trained deep learning model analysis
        
        Args:
            image: PIL Image
            
        Returns:
            (score, confidence, findings)
        """
        findings = []
        
        # Preprocess image
        inputs = self.processor(images=image, return_tensors="pt")
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        
        # Get model prediction
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits
            probabilities = F.softmax(logits, dim=-1)[0]
        
        # Model outputs: [real_probability, fake_probability]
        # Note: Some models might have reversed order, we'll check
        real_prob = probabilities[0].item()
        fake_prob = probabilities[1].item()
        
        # If they don't sum to ~1.0, we might have the order wrong
        # The dima806 model: index 0 = real, index 1 = fake
        
        # Calculate score (0-100 scale, higher = more real)
        score = real_prob * 100
        confidence = max(real_prob, fake_prob)  # How confident is the model?
        
        # Generate findings based on prediction
        if real_prob > 0.8:
            findings.append(f"ML model: High confidence REAL ({real_prob*100:.1f}%)")
        elif real_prob > 0.6:
            findings.append(f"ML model: Moderate confidence real ({real_prob*100:.1f}%)")
        elif real_prob > 0.4:
            findings.append(f"ML model: Uncertain ({real_prob*100:.1f}% real, {fake_prob*100:.1f}% fake)")
        elif real_prob > 0.2:
            findings.append(f"ML model: Moderate confidence FAKE ({fake_prob*100:.1f}%)")
        else:
            findings.append(f"ML model: High confidence FAKE ({fake_prob*100:.1f}%)")
        
        # Add technical details
        findings.append(f"Model confidence: {confidence*100:.1f}%")
        findings.append("Analyzed with pre-trained deepfake detector")
        
        return score, confidence, findings
    
    async def _statistical_analysis(self, image: Image.Image) -> tuple:
        """
        Fallback: Statistical analysis (Phase 1 approach)
        
        Returns:
            (score, confidence, findings)
        """
        findings = []
        score = 50
        confidence = 0.5
        
        # Convert to numpy for analysis
        img_array = np.array(image)
        
        # Check 1: Color distribution smoothness
        color_variance = np.var(img_array, axis=(0, 1))
        avg_variance = np.mean(color_variance)
        
        if avg_variance < 500:
            findings.append("Unusually smooth color distribution")
            score -= 20
            confidence += 0.1
        elif avg_variance > 3000:
            findings.append("Natural color variance detected")
            score += 10
            confidence += 0.1
        
        # Check 2: Edge sharpness
        gray = np.mean(img_array, axis=2)
        edges_y = np.abs(np.diff(gray, axis=0))
        edges_x = np.abs(np.diff(gray, axis=1))
        edge_strength = np.mean(edges_y) + np.mean(edges_x)
        
        if edge_strength < 5:
            findings.append("Weak edge definition (over-smoothed)")
            score -= 15
        elif edge_strength > 20:
            findings.append("Strong, natural edges")
            score += 15
        
        # Check 3: Noise patterns
        kernel_size = 8
        h, w = gray.shape
        local_vars = []
        
        for i in range(0, h - kernel_size, kernel_size):
            for j in range(0, w - kernel_size, kernel_size):
                patch = gray[i:i+kernel_size, j:j+kernel_size]
                local_vars.append(np.var(patch))
        
        noise_level = np.mean(local_vars)
        
        if noise_level < 10:
            findings.append("Suspiciously low noise (unnatural smoothness)")
            score -= 15
            confidence += 0.1
        else:
            findings.append("Natural noise patterns detected")
            score += 10
        
        # Check 4: Resolution patterns
        width, height = image.size
        ai_resolutions = [512, 768, 1024, 1536, 2048]
        
        if width in ai_resolutions and height in ai_resolutions:
            findings.append(f"Resolution ({width}x{height}) common in AI generators")
            score -= 10
        
        findings.append("Using statistical analysis (pre-trained model not available)")
        
        # Ensure valid ranges
        score = max(0, min(100, score))
        confidence = max(0.0, min(1.0, confidence))
        
        return score, confidence, findings
