import pandas as pd
import random

# Mock Data Generation
def generate_mock_data():
    """Generates mock user-item interactions and product metadata."""
    
    # 1. Product Metadata
    products = [
        {'item_id': 101, 'name': 'Wireless Headphones', 'category': 'Electronics'},
        {'item_id': 102, 'name': 'Smart Watch', 'category': 'Electronics'},
        {'item_id': 103, 'name': 'Running Shoes', 'category': 'Fashion'},
        {'item_id': 104, 'name': 'Laptop Backpack', 'category': 'Accessories'},
        {'item_id': 105, 'name': 'Gaming Mouse', 'category': 'Electronics'},
        {'item_id': 106, 'name': 'Mechanical Keyboard', 'category': 'Electronics'},
        {'item_id': 107, 'name': 'Coffee Maker', 'category': 'Home'},
        {'item_id': 108, 'name': 'Blender', 'category': 'Home'},
        {'item_id': 109, 'name': 'Yoga Mat', 'category': 'Fitness'},
        {'item_id': 110, 'name': 'Dumbbell Set', 'category': 'Fitness'},
    ]
    product_df = pd.DataFrame(products)
    
    # 2. User-Item Interactions (Mock)
    # We won't strictly use a matrix here for the mock, but the structure is implied.
    # In a real scenario, this would be a loaded sparse matrix or user-item dataframe.
    
    return product_df

# Load data once
product_df = generate_mock_data()

def get_recommendations(user_id, num_recommendations=5):
    """
    Generates recommendations for a given user_id.
    
    Args:
        user_id (str or int): The user ID to get recommendations for.
        num_recommendations (int): Number of items to recommend.
        
    Returns:
        list: A list of dictionaries containing recommended item details.
    """
    
    # Simulate "User Not Found" or Cold Start -> Return Popular Items
    # For this mock, let's say user_ids > 1000 are "new" users who get generic recommendations.
    # Everything else gets "personalized" (randomized) results from specific categories to mimic personalization.
    
    try:
        user_id_int = int(user_id)
    except ValueError:
        # If user_id is not an integer, treat as new/invalid user for this logic
         user_id_int = 9999

    # Logic:
    # If user_id is even: Recommend Electronics & Accessories
    # If user_id is odd: Recommend Home & Fitness
    # If user_id > 1000: Recommend "Popular" (Top 5 items from list)
    
    if user_id_int > 1000:
        # Fallback / Popular items
        recs = product_df.head(num_recommendations)
        return recs.to_dict(orient='records')
    
    if user_id_int % 2 == 0:
        # "Personalized" for even users
        filtered = product_df[product_df['category'].isin(['Electronics', 'Accessories'])]
    else:
        # "Personalized" for odd users
        filtered = product_df[product_df['category'].isin(['Home', 'Fitness', 'Fashion'])]
        
    # Sample from the filtered list to simulate "model prediction"
    # If not enough items, just take what we have
    n = min(len(filtered), num_recommendations)
    recs = filtered.sample(n=n)
    
    return recs.to_dict(orient='records')
