import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def load_products():
    with open('products.json', 'r') as f:
        return json.load(f)

def search_live_products(query, max_price=None):
    api_key = os.getenv("SEARCHAPI_KEY")
    if not api_key:
        return None

    print(f"Searching SearchApi.io for: {query}")
    params = {
        "engine": "google_shopping",
        "q": query,
        "api_key": api_key,
        "num": 20, # Fetch more results for "Show More"
        "gl": "in", # Set location to India
        "hl": "en", # Set language to English
        "currency": "INR" # Request INR currency
    }
    
    if max_price:
        # SearchApi uses 'tbs' for filtering similar to Google
        params["tbs"] = f"mr:1,price:1,ppr_max:{max_price},merchagg:m7388148" # merchagg is optional, but mr:1,price:1 is standard

    try:
        response = requests.get("https://www.searchapi.io/api/v1/search", params=params)
        results = response.json()
        
        if "shopping_results" not in results:
            return None
            
        products = []
        for item in results["shopping_results"]:
            products.append({
                "product": {
                    "id": item.get("product_id", item.get("position")),
                    "name": item.get("title"),
                    "price": item.get("price", "N/A"),
                    "description": item.get("snippet", item.get("source", "No description available")),
                    "link": item.get("link") if item.get("link") else f"https://www.google.com/search?q={item.get('title')}&tbm=shop",
                    "image": item.get("thumbnail"),
                    "source": item.get("source", "Online Store"),
                    "rating": item.get("rating"),
                    "reviews": item.get("reviews")
                },
                "score": 10,
                "reasons": ["Found online matching your query", f"Price: {item.get('price')}"]
            })
        return products
    except Exception as e:
        print(f"SearchApi Error: {e}")
        return None

def get_recommendations(query, max_price=None):
    # 1. Try Live Search first
    live_results = search_live_products(query, max_price)
    if live_results:
        return live_results

    # 2. Fallback to Local Data
    print("Falling back to local data...")
    products = load_products()
    recommendations = []
    
    query = query.lower()
    
    for product in products:
        score = 0
        reasons = []
        
        # Simple keyword matching
        if product['category'] in query:
            score += 3
            reasons.append(f"Matches category '{product['category']}'")
            
        for feature in product['features']:
            if feature.lower() in query:
                score += 1
                reasons.append(f"Has feature '{feature}'")
                
        if product['name'].lower() in query:
            score += 5
            reasons.append("Exact name match")

        # Price filtering
        if max_price is not None:
            if product['price'] > max_price:
                continue # Skip if over budget
            else:
                score += 1 # Bonus for being within budget
        
        # Add to results if relevant
        if score > 0:
            recommendations.append({
                "product": product,
                "score": score,
                "reasons": reasons
            })
    
    # Sort by score descending
    recommendations.sort(key=lambda x: x['score'], reverse=True)
    
    return recommendations # Return all found recommendations
