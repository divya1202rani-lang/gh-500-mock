import os

def connect_to_service():
    api_key = os.getenv("API_KEY")
    print("Connecting to service...")

connect_to_service()