import os 
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = "Car Price Prediction API"
    # in case the first case fails, give it a fallback option
    API_KEY = os.getenv('API_KEY','demo-key')               # (actual,actual_absent)
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY','secret')
    JWT_ALGORITHM = 'HS256'
    REDIS_URL = os.getenv('REDIS_URL','redis://localhost:6379')
    MODEL_PATH = 'app/models/model.pkl'
    
# to use in other files 
settings = Settings()