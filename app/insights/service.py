class InsightService:
    def latest(self):
        return {
            "level": "NORMAL",
            "pattern": "STABLE",
            
            "insight":
                "All systems are operating within normal parameters. No anomalies detected. Confidence level is high at 95%.",
            "suggestion":
                "Continue monitoring. No immediate actions required.",
            "observer_confidence": 0.95
        }