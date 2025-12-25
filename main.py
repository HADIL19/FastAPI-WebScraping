from fastapi import FastAPI
from app.routers.scrape_routes import router as scrape_router

app = FastAPI(
    title="Web Scraper API",
    version="1.0.0"
)

app.include_router(scrape_router)
