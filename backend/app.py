from flask import Flask, request, jsonify
from flask_cors import CORS
from recommender import get_recommendations
import re

app = Flask(__name__)
CORS(app)

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.json
    query = data.get('query', '')
    
    # Extract price from query (simple regex for "under $X" or "below X")
    price_match = re.search(r'(?:under|below|less than)\s?\$?(\d+)', query.lower())
    max_price = int(price_match.group(1)) if price_match else None
    
    recommendations = get_recommendations(query, max_price)
    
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
