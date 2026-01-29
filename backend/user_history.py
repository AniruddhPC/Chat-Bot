import pandas as pd
import os
from collections import Counter

# Cache for loaded data
_users_cache = None

def get_dataset_path():
    """Get the path to the CSV file."""
    return os.path.join(os.path.dirname(__file__), '..', 'dataset', 'customer_purchase_history.csv')

def load_sample_users(count=5):
    """Load sample users from the order history CSV."""
    global _users_cache
    
    if _users_cache is not None:
        return _users_cache
    
    try:
        df = pd.read_csv(get_dataset_path(), low_memory=False)
        
        # Get unique customers
        unique_customers = df['CustomerID'].dropna().unique()[:count]
        
        users = []
        for customer_id in unique_customers:
            customer_orders = df[df['CustomerID'] == customer_id]
            
            if len(customer_orders) == 0:
                continue
            
            # Get customer name
            name = customer_orders['Name'].iloc[0]
            
            # Get purchase categories and their frequencies
            categories = customer_orders['ProductCategory'].dropna().tolist()
            category_counts = Counter(categories)
            top_categories = [cat for cat, _ in category_counts.most_common(3)]
            
            # Calculate average spend
            total_spent = customer_orders['FinalPrice'].sum()
            avg_order_value = customer_orders['FinalPrice'].mean()
            
            # Get sample products purchased
            products = customer_orders['Product'].unique()[:5].tolist()
            
            users.append({
                'id': customer_id,
                'name': name,
                'order_count': len(customer_orders),
                'top_categories': top_categories,
                'avg_order_value': round(avg_order_value, 2),
                'total_spent': round(total_spent, 2),
                'sample_products': products
            })
        
        _users_cache = users
        return users
        
    except Exception as e:
        print(f"Error loading users: {e}")
        return []

def get_user_preferences(user_id):
    """Get inferred preferences for a specific user based on their order history."""
    try:
        df = pd.read_csv(get_dataset_path(), low_memory=False)
        customer_orders = df[df['CustomerID'] == user_id]
        
        if len(customer_orders) == 0:
            return None
        
        # Extract categories
        categories = customer_orders['ProductCategory'].dropna().tolist()
        category_counts = Counter(categories)
        top_categories = [cat for cat, _ in category_counts.most_common()]
        
        # Map categories to our frontend category chips
        category_mapping = {
            'Electronics': ['Electronics', 'Phones', 'Laptops'],
            'Clothing': ['Accessories', 'Fashion'],
            'Books': ['Books'],
            'Furniture': ['Home'],
            'Groceries': ['Home', 'Kitchen'],
            'Sports': ['Sports'],
            'Wearable': ['Wearables'],
            'Audio': ['Audio'],
            'Beauty': ['Beauty'],
            'Games': ['Gaming'],
            'Gaming': ['Gaming'],
            'Cameras': ['Cameras'],
            'Kitchen': ['Kitchen'],
            'Phones': ['Phones'],
            'Laptops': ['Laptops']
        }
        
        mapped_categories = set()
        for cat in top_categories:
            if cat in category_mapping:
                mapped_categories.update(category_mapping[cat])
        
        # Infer usage types based on purchase patterns
        usage_types = []
        products_lower = ' '.join(customer_orders['Product'].dropna().tolist()).lower()
        
        if 'fitness' in products_lower or 'sports' in products_lower or 'running' in products_lower:
            usage_types.append('Fitness')
        if 'office' in products_lower or 'laptop' in products_lower or 'professional' in products_lower:
            usage_types.append('Professional')
        if 'gaming' in products_lower or 'headphones' in products_lower:
            usage_types.append('Gaming')
        if 'casual' in products_lower or 'everyday' in products_lower:
            usage_types.append('Casual')
        
        # Default to Daily Use if no specific usage detected
        if not usage_types:
            usage_types = ['Daily Use']
        
        # Calculate budget range based on past purchases
        prices = customer_orders['FinalPrice'].dropna()
        min_budget = max(0, int(prices.min() * 0.5))
        max_budget = int(prices.max() * 1.5)
        
        # Extract brands from product names (simplified)
        products = customer_orders['Product'].dropna().tolist()
        common_brands = []
        brand_keywords = ['Sony', 'Samsung', 'Nike', 'Adidas', 'Apple', 'Dell', 'Levi', 'Ashley']
        for brand in brand_keywords:
            if any(brand.lower() in p.lower() for p in products):
                common_brands.append(brand)
        
        return {
            'categories': list(mapped_categories) if mapped_categories else ['Electronics'],
            'usageTypes': usage_types,
            'minBudget': min_budget,
            'maxBudget': max_budget,
            'brands': ', '.join(common_brands[:3]),
            'topPurchaseCategories': top_categories[:3]
        }
        
    except Exception as e:
        print(f"Error getting user preferences: {e}")
        return None
