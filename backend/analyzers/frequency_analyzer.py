"""
Level 2 Analyzer: Frequency Domain Analysis
Uses Discrete Cosine Transform to detect GAN artifacts
"""
import cv2
import numpy as np
from scipy.fftpack import dct
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class FrequencyAnalyzer:
    """Analyzes frequency domain characteristics of images"""
    
    def __init__(self):
        self.name = "Frequency Analyzer"
        
    async def analyze(self, image_path: str) -> Dict[str, Any]:
        """
        Analyze image frequency spectrum for GAN artifacts
        
        GANs often produce characteristic high-frequency patterns that
        differ from natural images or traditional compression.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Dictionary containing:
            - score: 0-100 (0 = likely AI, 100 = likely real)
            - findings: List of discoveries
            - frequency_stats: Statistical measures
        """
        try:
            # Read image
            image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            if image is None:
                raise ValueError("Could not read image")
            
            # Resize for consistent analysis (512x512)
            image = cv2.resize(image, (512, 512))
            
            findings = []
            score = 50  # Neutral starting point
            
            # Apply 2D DCT
            dct_coeffs = dct(dct(image.T, norm='ortho').T, norm='ortho')
            
            # Analyze high-frequency components
            # Real photos have natural high-frequency patterns from edges/textures
            # AI images often have unusual high-frequency artifacts from GAN upsampling
            
            # Split into frequency bands
            h, w = dct_coeffs.shape
            low_freq = dct_coeffs[:h//4, :w//4]
            mid_freq = dct_coeffs[h//4:h//2, w//4:w//2]
            high_freq = dct_coeffs[h//2:, w//2:]
            
            # Calculate energy in each band
            low_energy = np.sum(np.abs(low_freq))
            mid_energy = np.sum(np.abs(mid_freq))
            high_energy = np.sum(np.abs(high_freq))
            
            total_energy = low_energy + mid_energy + high_energy
            
            if total_energy > 0:
                low_ratio = low_energy / total_energy
                mid_ratio = mid_energy / total_energy
                high_ratio = high_energy / total_energy
            else:
                low_ratio = mid_ratio = high_ratio = 0
            
            # Natural images typically have: 70-85% low, 10-20% mid, 5-10% high
            # AI images often have: unusual high-frequency patterns
            
            if high_ratio > 0.15:
                findings.append(f"Elevated high-frequency energy ({high_ratio:.2%})")
                score = 35  # Suspicious
            elif high_ratio < 0.03:
                findings.append(f"Suspiciously low high-frequency content ({high_ratio:.2%})")
                score = 40  # Also suspicious (over-smoothed)
            else:
                findings.append(f"Normal frequency distribution")
                score = 70
            
            # Check for grid-like artifacts (common in GANs at 8x8 or 16x16 blocks)
            grid_artifact_score = self._detect_grid_artifacts(dct_coeffs)
            
            if grid_artifact_score > 0.6:
                findings.append("Grid-like frequency patterns detected (GAN artifact)")
                score -= 30
            elif grid_artifact_score > 0.4:
                findings.append("Mild grid patterns in frequency domain")
                score -= 15
            
            # Analyze coefficient distribution
            # Real images follow Laplacian distribution, AI images may deviate
            coeffs_flat = dct_coeffs.flatten()
            kurtosis = self._calculate_kurtosis(coeffs_flat)
            
            if kurtosis < 2 or kurtosis > 15:
                findings.append(f"Unusual coefficient distribution (kurtosis: {kurtosis:.2f})")
                score -= 10
            
            # Ensure score stays in valid range
            score = max(0, min(100, score))
            
            frequency_stats = {
                "low_freq_ratio": round(low_ratio, 4),
                "mid_freq_ratio": round(mid_ratio, 4),
                "high_freq_ratio": round(high_ratio, 4),
                "grid_artifact_score": round(grid_artifact_score, 4),
                "kurtosis": round(kurtosis, 4)
            }
            
            return {
                "score": round(score, 2),
                "findings": findings,
                "frequency_stats": frequency_stats,
                "analysis_level": "Level 2: Frequency"
            }
            
        except Exception as e:
            logger.error(f"Frequency analysis failed: {e}")
            return {
                "score": 50,
                "findings": [f"Analysis error: {str(e)}"],
                "frequency_stats": {},
                "analysis_level": "Level 2: Frequency"
            }
    
    def _detect_grid_artifacts(self, dct_coeffs: np.ndarray) -> float:
        """
        Detect periodic grid patterns in DCT coefficients
        Returns score from 0 (no grid) to 1 (strong grid pattern)
        """
        try:
            # Apply 2D FFT to DCT coefficients to find periodic patterns
            fft = np.fft.fft2(dct_coeffs)
            fft_magnitude = np.abs(fft)
            
            # Look for peaks at regular intervals (8, 16, 32 pixels)
            h, w = fft_magnitude.shape
            
            # Check specific frequencies corresponding to 8x8, 16x16 blocks
            target_freqs = [h//8, h//16, h//32, h//64]
            
            peak_strength = 0
            for freq in target_freqs:
                if freq > 0 and freq < h//2:
                    peak_val = fft_magnitude[freq, freq]
                    avg_val = np.mean(fft_magnitude)
                    if avg_val > 0:
                        peak_strength += (peak_val / avg_val) / len(target_freqs)
            
            # Normalize to 0-1 range
            grid_score = min(1.0, peak_strength / 10.0)
            return grid_score
            
        except Exception:
            return 0.0
    
    def _calculate_kurtosis(self, data: np.ndarray) -> float:
        """Calculate kurtosis (tailedness) of distribution"""
        try:
            mean = np.mean(data)
            std = np.std(data)
            if std == 0:
                return 0.0
            
            normalized = (data - mean) / std
            kurtosis = np.mean(normalized ** 4)
            return kurtosis
            
        except Exception:
            return 3.0  # Normal distribution has kurtosis of 3
