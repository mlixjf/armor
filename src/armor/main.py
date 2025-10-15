from fastapi import FastAPI

from armor.config import settings

app = FastAPI(title=settings.app_name, version=settings.app_version)
