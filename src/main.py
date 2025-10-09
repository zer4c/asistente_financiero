from contextlib import asynccontextmanager

from fastapi import FastAPI

import src.modules.auth.route as auth_routes
import src.modules.incomes.route as income_routes
import src.modules.users.route as user_routes
from src.db.database import iniciate_database


@asynccontextmanager
async def iniciate_app(app: FastAPI):
    iniciate_database()
    yield
    print("cierre")


app = FastAPI(lifespan=iniciate_app)

app.include_router(user_routes.route, prefix="/users")
app.include_router(auth_routes.route, prefix="/auth")
app.include_router(income_routes.route, prefix="/income")
