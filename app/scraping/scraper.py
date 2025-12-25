import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

def scrape_product(url: str):
    """Scraper multi-site : Jumia, Amazon, eBay"""

    # ---------- JUMIA via API interne ----------
    if "jumia" in url:
        try:
            product_id = url.split("-")[-1].split(".")[0]
            api_url = f"https://www.jumia.dz/api/catalog/product/{product_id}"
            r = requests.get(api_url)
            r.raise_for_status()
            data = r.json()
            return {
                "site": "Jumia",
                "title": data.get("name"),
                "price": data.get("prices", {}).get("price"),
                "image": data.get("media", {}).get("images", [{}])[0].get("url")
            }
        except Exception as e:
            return {"error": f"Erreur Jumia : {e}"}

    # ---------- AMAZON ----------
    elif "amazon" in url:
        try:
            r = requests.get(url, headers=headers)
            r.raise_for_status()
            soup = BeautifulSoup(r.text, "lxml")

            title_elem = soup.find(id="productTitle")
            price_elem = soup.find("span", class_="a-price-whole")
            img_elem = soup.find("img", id="landingImage")

            return {
                "site": "Amazon",
                "title": title_elem.text.strip() if title_elem else None,
                "price": price_elem.text.strip() if price_elem else None,
                "image": img_elem.get("src") if img_elem else None
            }
        except Exception as e:
            return {"error": f"Erreur Amazon : {e}"}

    # ---------- EBAY ----------
    elif "ebay" in url:
        try:
            r = requests.get(url, headers=headers)
            r.raise_for_status()
            soup = BeautifulSoup(r.text, "lxml")

            title_elem = soup.find("h1", id="itemTitle")
            price_elem = soup.find("span", id="prcIsum")
            img_elem = soup.find("img", id="icImg")

            return {
                "site": "eBay",
                "title": title_elem.text.strip().replace("Details about  \xa0", "") if title_elem else None,
                "price": price_elem.text.strip() if price_elem else None,
                "image": img_elem.get("src") if img_elem else None
            }
        except Exception as e:
            return {"error": f"Erreur eBay : {e}"}

    else:
        return {"error": "Site non supporté. Support : Jumia, Amazon, eBay"}
