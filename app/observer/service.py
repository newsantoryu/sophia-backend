class ObserverService:
    def current_context(self):
        return {
            "state": "NORMAL",
            "pattern": "STABLE",

            "active_domains": [
                "audio", 
                "power"
            ],
            "confidence": 0.95
        }