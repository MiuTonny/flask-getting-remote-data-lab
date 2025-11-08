# lib/GetRequester.py
import requests
import json

class GetRequester:
    def __init__(self, url: str):
        self.url = url

    def get_response_body(self) -> bytes:
        # Query endpoint and return raw text
        resp = requests.get(self.url, timeout=10)
        resp.raise_for_status()
        return resp.content

    def load_json(self):
        # Convert raw text to Python (JSON)
        body = self.get_response_body()
        return json.loads(body)



    
