from flask import Flask, request, jsonify
from flask_cors import CORS
from recommender import get_recommendations
from user_history import load_sample_users, get_user_preferences
import re

app = Flask(__name__)
CORS(app)

@app.route('/api/users', methods=['GET'])
def get_users():
    """Get list of sample users from order history."""
    users = load_sample_users(5)
    return jsonify({
        "users": [
            {
                "id": u['id'],
                "name": u['name'],
                "order_count": u['order_count'],
                "top_categories": u['top_categories'],
                "avg_order_value": u['avg_order_value']
            }
            for u in users
        ]
    })

@app.route('/api/user/<user_id>/preferences', methods=['GET'])
def get_user_prefs(user_id):
    """Get inferred preferences for a specific user."""
    preferences = get_user_preferences(user_id)
    if preferences:
        return jsonify({"preferences": preferences})
    return jsonify({"error": "User not found"}), 404

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.json
    query = data.get('query', '')
    preferences = data.get('preferences', {})
    
    # Extract preferences
    categories = preferences.get('categories', [])
    usage_types = preferences.get('usageTypes', [])
    min_budget = preferences.get('minBudget', 0)
    max_budget = preferences.get('maxBudget', None)
    brands = preferences.get('brands', '')
    
    # Extract price from query (simple regex for "under $X" or "below X")
    price_match = re.search(r'(?:under|below|less than)\s?\$?(\d+)', query.lower())
    if price_match:
        query_max_price = int(price_match.group(1))
        # Use the lower of query price and preference max budget
        if max_budget:
            max_budget = min(max_budget, query_max_price)
        else:
            max_budget = query_max_price
    
    recommendations = get_recommendations(
        query, 
        max_price=max_budget, 
        min_price=min_budget,
        categories=categories,
        usage_types=usage_types,
        brands=brands
    )
    
    response = []
    for rec in recommendations:
        product = rec['product']
        response.append({
            "id": product['id'],
            "name": product['name'],
            "price": product['price'],
            "description": product['description'],
            "reasons": rec['reasons'],
            "link": product['link'],
            "image": product.get('image'),
            "source": product.get('source'),
            "rating": product.get('rating'),
            "reviews": product.get('reviews')
        })
        
    return jsonify({
        "response": "Here are some products that match your request:",
        "products": response
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)

