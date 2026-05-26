import requests
import json

class OpenRouterProvider:

    def __init__(self, api_key):
        self.api_key = api_key
        self.url = "https://openrouter.ai/api/v1/chat/completions"

    def generate(self, prompt:str, model:str)->str:
        print("ejecutando provider")
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.8
        }

        response = requests.post(
            self.url,
            headers=headers,
            data=json.dumps(payload)
        )

        result = response.json()

        return result["choices"][0]["message"]["content"]
