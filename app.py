from flask import Flask, request, jsonify, render_template
from model import get_recommendations

app = Flask(__name__)

@app.route('/')
def home():
    """Renders the main page."""
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    """
    API Endpoint to get recommendations.
    Expected Input: JSON { 'user_id': <int/str> }
    Output: JSON { 'recommendations': [ {item1}, {item2}, ... ] }
    """
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        
        if not user_id:
            return jsonify({'error': 'User ID is required'}), 400
            
        recommendations = get_recommendations(user_id)
        
        return jsonify({
            'user_id': user_id,
            'recommendations': recommendations
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
