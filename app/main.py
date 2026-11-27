from fastapi import FastAPI

from app.routes import health, orders

app = FastAPI(title="RAYY take-home")

app.include_router(health.router)
app.include_router(orders.router)
