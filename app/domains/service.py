class DomainService:

    def list_domains(self):

        return [

            {
                "id": "audio",
                "name": "Audio Cognition",
                "status": "ACTIVE",
                "version": "1.0"
            },

            {
                "id": "power",
                "name": "Power Cognition",
                "status": "ACTIVE",
                "version": "1.0"
            }

        ]