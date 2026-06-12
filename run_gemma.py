import requests

# رابط تشغيل نموذج google/gemma-4-12B-it الذكي ومتعدد المهام
API_URL = "https://api-inference.huggingface.co/models/google/gemma-4-12B-it"
HEADERS = {"Authorization": "Bearer YOUR_HF_TOKEN_HERE"}

def query_gemma(payload):
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    return response.json()

print("برنامج تشغيل gemma-4-12B-it جاهز!")
