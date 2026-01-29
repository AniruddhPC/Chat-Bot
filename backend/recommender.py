import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def load_products():
    with open('products.json', 'r') as f:
        return json.load(f)

def search_live_products(query, max_price=None, min_price=None, categories=None, usage_types=None, brands=None):
    api_key = os.getenv("SEARCHAPI_KEY")
    if not api_key:
        return None

    # Build enhanced query with preferences
    enhanced_query = query
    
    # Add categories to query
    if categories and len(categories) > 0:
        enhanced_query = f"{' '.join(categories)} {enhanced_query}"
    
    # Add usage types to query
    if usage_types and len(usage_types) > 0:
        enhanced_query = f"{enhanced_query} for {' '.join(usage_types)}"
    
    # Add brands to query
    if brands and brands.strip():
        enhanced_query = f"{brands} {enhanced_query}"

    print(f"Searching SearchApi.io for: {enhanced_query}")
    params = {
        "engine": "google_shopping",
        "q": enhanced_query,
        "api_key": api_key,
        "num": 20, # Fetch more results for "Show More"
        "gl": "in", # Set location to India
        "hl": "en", # Set language to English
        "currency": "INR" # Request INR currency
    }
    
    # Build price filter
    if max_price or min_price:
        price_filter = "mr:1,price:1"
        if min_price and min_price > 0:
            price_filter += f",ppr_min:{min_price}"
        if max_price:
            price_filter += f",ppr_max:{max_price}"
        params["tbs"] = price_filter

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

def get_recommendations(query, max_price=None, min_price=None, categories=None, usage_types=None, brands=None):
    # 1. Try Live Search first
    live_results = search_live_products(query, max_price, min_price, categories, usage_types, brands)
    if live_results:
        return live_results

    # 2. Fallback to Local Data
    print("Falling back to local data...")
    products = load_products()
    recommendations = []
    
    query_lower = query.lower()
    categories_lower = [c.lower() for c in (categories or [])]
    usage_types_lower = [u.lower() for u in (usage_types or [])]
    brands_lower = brands.lower() if brands else ""
    
    for product in products:
        score = 0
        reasons = []
        
        # Category filter - if categories specified, product must match
        if categories_lower:
            if product['category'].lower() in categories_lower:
                score += 5
                reasons.append(f"Matches category '{product['category']}'")
            else:
                continue  # Skip if doesn't match selected categories
        elif product['category'] in query_lower:
            score += 3
            reasons.append(f"Matches category '{product['category']}'")
        
        # Usage type matching - check features for usage type keywords
        if usage_types_lower:
            for usage in usage_types_lower:
                for feature in product['features']:
                    if usage in feature.lower():
                        score += 2
                        reasons.append(f"Good for {usage}")
                        break
        
        # Brand matching
        if brands_lower:
            if any(brand.strip() in product['name'].lower() for brand in brands_lower.split(',')):
                score += 3
                reasons.append("Matches preferred brand")
            
        for feature in product['features']:
            if feature.lower() in query_lower:
                score += 1
                reasons.append(f"Has feature '{feature}'")
                
        if product['name'].lower() in query_lower:
            score += 5
            reasons.append("Exact name match")

        # Price filtering - check both min and max
        product_price = product['price']
        if min_price is not None and product_price < min_price:
            continue  # Skip if below minimum budget
        if max_price is not None and product_price > max_price:
            continue  # Skip if over budget
        
        if max_price is not None or min_price is not None:
            score += 1  # Bonus for being within budget
            reasons.append("Within your budget")
        
        # Add to results if relevant
        if score > 0:
            recommendations.append({
                "product": product,
                "score": score,
                "reasons": reasons
            })
    
    # Sort by score descending
    recommendations.sort(key=lambda x: x['score'], reverse=True)
    
    return recommendations  # Return all found recommendations
