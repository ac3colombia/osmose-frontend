from fastapi import FastAPI

from modules.dependencies import database

from . import insight, update

app = FastAPI()


@app.on_event("startup")
async def startup() -> None:
    await database.startup()


# Add routes

app.include_router(insight.router)
app.include_router(update.router)

# AC3 24-dic-2026: la web (osmose.ac3.org.co) lee /control/*.json desde osmose.ac3.org.co; solo lectura (GET).
from fastapi.middleware.cors import CORSMiddleware  # noqa: E402

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://osmose.ac3.org.co"],
    allow_methods=["GET"],
)
