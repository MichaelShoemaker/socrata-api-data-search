from flask import Flask, render_template, request, jsonify
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

SOCRATA_CATALOG_API = "https://api.us.socrata.com/api/catalog/v1"

@app.route('/')
def index():
    """Render the main search interface"""
    return render_template('index.html')

@app.route('/api/search', methods=['GET'])
def search():
    """
    Search Socrata datasets by keyword
    Query params:
    - q: search query (required)
    - limit: number of results to return (default: 10, max: 100)
    """
    query = request.args.get('q', '').strip()
    limit = request.args.get('limit', '10')
    
    if not query:
        return jsonify({'error': 'Query parameter "q" is required'}), 400
    
    try:
        limit = int(limit)
        if limit < 1 or limit > 100:
            limit = 10
    except ValueError:
        limit = 10
    
    try:
        # Search Socrata catalog
        params = {
            'q': query,
            'limit': limit,
            'only': 'datasets'  # Only return datasets, not other resource types
        }
        
        response = requests.get(SOCRATA_CATALOG_API, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        results = data.get('results', [])
        
        # Format results for easier consumption
        formatted_results = []
        for item in results:
            resource = item.get('resource', {})
            metadata = item.get('metadata', {})
            classification = item.get('classification', {})
            permalink = item.get('permalink', '')
            
            formatted_results.append({
                'name': resource.get('name', 'Untitled'),
                'description': resource.get('description', 'No description available'),
                'id': resource.get('id', ''),
                'permalink': permalink,
                'api_endpoint': f"https://{metadata.get('domain', '')}/resource/{resource.get('id', '')}.json" if metadata.get('domain') and resource.get('id') else None,
                'domain': metadata.get('domain', ''),
                'category': classification.get('domain_category', 'Uncategorized'),
                'tags': classification.get('domain_tags', []),
                'updated_at': resource.get('updatedAt', ''),
                'created_at': resource.get('createdAt', ''),
                'type': resource.get('type', ''),
                'view_count': resource.get('page_views', {}).get('page_views_total', 0) if resource.get('page_views') else 0
            })
        
        return jsonify({
            'query': query,
            'limit': limit,
            'result_count': len(formatted_results),
            'results': formatted_results
        })
        
    except requests.RequestException as e:
        return jsonify({'error': f'Failed to fetch data from Socrata API: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

