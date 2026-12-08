import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("MODEL_API_KEY")
model_name = os.getenv("MODEL_NAME")
api_env = os.getenv("APP_ENV")

if api_key:
    print("API Key 설정 확인 : 성공")
else:
    print("API Key 설정 확인 : 실패")

print(f"사용 모델: {model_name}")
print(f"환경 설정: {api_env}")