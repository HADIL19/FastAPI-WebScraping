from fastapi import APIRouter, Query
from app.scraping.scraper import scrape_product

router = APIRouter(prefix="/scrape", tags=["Scraping"])

@router.get("/product")
def scrape_product_route(url: str = Query(..., description="URL du produit à scraper")):
    data = scrape_product(url)
    return data
