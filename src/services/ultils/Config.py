import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    ENDPOINT = os.getenv("ENDPONIT")
    KEY = os.getenv("SUBSCRIPTION_KEY")
    AZURE_STORAGE_CONNETION_STRING = os.getenv("AZURE_STORAGE_CONNETION_STRING")
    CONTAINER_NAME = os.getenv("CONTAINER_NAME")