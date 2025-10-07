from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.db.database import iniciate_database
import src.modules.users.route as user_routes 

@asynccontextmanager
async def iniciate_app(app: FastAPI):
    iniciate_database()
    yield
    print("cierre")


app = FastAPI(lifespan=iniciate_app)

app.include_router(user_routes.router, prefix="/user")
