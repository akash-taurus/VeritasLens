"""
Credibility Scorer: Combines multiple analysis levels
Calculates final trust score using weighted formula
"""
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)


class CredibilityScorer:
    """Combines multiple forensic tests into a single credibility score"""
    
    def __init__(self):
        self.name = "Credibility Scorer"
    
    def calculate_score(self, 
                       metadata_score: float,
                       frequency_score: float,
                       ml_score: float,
                       weights: Dict[str, float] = None) -> Dict[str, Any]:
        """
        Calculate final credibility score using weighted formula:
        S = w₁M + w₂F + w₃B
        
        Args:
            metadata_score: Level 1 score (0-100)
            frequency_score: Level 2 score (0-100)
            ml_score: Level 3 score (0-100)
            weights: Optional weight overrides {'metadata': w1, 'frequency': w2, 'ml': w3}
        
        Returns:
            Dictionary containing:
            - score: Final credibility score (0-100)
            - trust_level: Human-readable level
            - findings: Aggregated insights
            - breakdown: Individual scores
        """
        try:
            # Default weights
            default_weights = {
                "metadata": 0.3,  # Less reliable (can be stripped)
                "frequency": 0.3,  # Moderate reliability
                "ml": 0.4          # Most reliable (if using good model)
            }
            
            # Use provided weights or defaults
            if weights is None:
                weights = default_weights
            else:
                # Merge with defaults
                weights = {**default_weights, **weights}
            
            # Normalize weights to sum to 1.0
            total_weight = sum(weights.values())
            if total_weight > 0:
                weights = {k: v/total_weight for k, v in weights.items()}
            
            # Calculate weighted score
            final_score = (
                weights["metadata"] * metadata_score +
                weights["frequency"] * frequency_score +
                weights["ml"] * ml_score
            )
            
            # Determine trust level
            trust_level = self._get_trust_level(final_score)
            
            # Generate findings based on score patterns
            findings = self._generate_findings(
                final_score, 
                metadata_score, 
                frequency_score, 
                ml_score
            )
            
            return {
                "score": round(final_score, 2),
                "trust_level": trust_level,
                "findings": findings,
                "breakdown": {
                    "metadata": round(metadata_score, 2),
                    "frequency": round(frequency_score, 2),
                    "ml": round(ml_score, 2)
                },
                "weights_used": {k: round(v, 2) for k, v in weights.items()}
            }
            
        except Exception as e:
            logger.error(f"Score calculation failed: {e}")
            return {
                "score": 50,
                "trust_level": "Unknown",
                "findings": [f"Scoring error: {str(e)}"],
                "breakdown": {},
                "weights_used": {}
            }
    
    def _get_trust_level(self, score: float) -> str:
        """Convert numerical score to human-readable trust level"""
        if score >= 80:
            return "High Confidence - Likely Authentic"
        elif score >= 60:
            return "Moderate Confidence - Probably Authentic"
        elif score >= 40:
            return "Uncertain - Manual Review Recommended"
        elif score >= 20:
            return "Low Confidence - Likely AI-Generated"
        else:
            return "Very High Suspicion - Likely AI-Generated"
    
    def _generate_findings(self, 
                          final_score: float,
                          metadata: float,
                          frequency: float,
                          ml: float) -> List[str]:
        """Generate summary findings based on score patterns"""
        findings = []
        
        # Overall assessment
        if final_score >= 70:
            findings.append("✓ Multiple indicators suggest authentic content")
        elif final_score <= 30:
            findings.append("⚠ Multiple indicators suggest AI generation")
        else:
            findings.append("⚠ Mixed signals - further investigation recommended")
        
        # Analyze agreement between tests
        scores = [metadata, frequency, ml]
        score_range = max(scores) - min(scores)
        
        if score_range < 20:
            findings.append("✓ All analysis methods show strong agreement")
        elif score_range > 40:
            findings.append("⚠ Significant disagreement between analysis methods")
        
        # Highlight strongest/weakest indicators
        if metadata < 30:
            findings.append("⚠ Metadata analysis raises concerns")
        if frequency < 30:
            findings.append("⚠ Frequency analysis detected anomalies")
        if ml < 30:
            findings.append("⚠ ML model flagged suspicious patterns")
        
        if metadata > 70:
            findings.append("✓ Metadata supports authenticity")
        if frequency > 70:
            findings.append("✓ Natural frequency patterns detected")
        if ml > 70:
            findings.append("✓ ML analysis supports authenticity")
        
        return findings
