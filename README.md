# Socrata API Data Search

A beautiful web application for searching through thousands of open data sources from the Socrata platform. Search for datasets by keywords like "crime", "311", "Child Care cost" and get relevant results with configurable limits.

## Features

- 🔍 **Keyword Search**: Search across all Socrata datasets using natural language queries
- 🎚️ **Configurable Results**: Specify how many results you want (1-100)
- 🎨 **Modern UI**: Beautiful, responsive design that works on all devices
- ⚡ **Fast**: Real-time search results from Socrata's catalog API
- 📊 **Rich Metadata**: View dataset descriptions, categories, tags, and more
- 🔗 **Direct Links**: Quick access to dataset pages and API endpoints

## Installation

1. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   python app.py
   ```

3. **Open your browser**:
   Navigate to `http://localhost:5000`

## Usage

1. Enter your search keywords in the search box (e.g., "crime", "311", "Child Care cost")
2. Optionally adjust the number of results you want (default is 10, max is 100)
3. Click "Search" to find relevant Socrata datasets
4. Browse the results and click on links to view datasets or access API endpoints

## API Endpoints

### Search Datasets
```
GET /api/search?q=<query>&limit=<number>
```

**Parameters**:
- `q` (required): Search query/keywords
- `limit` (optional): Number of results to return (default: 10, max: 100)

**Example**:
```bash
curl "http://localhost:5000/api/search?q=crime&limit=5"
```

### Health Check
```
GET /api/health
```

Returns the health status of the API.

## Example Searches

- **Crime Data**: Search for "crime" to find crime statistics datasets
- **311 Services**: Search for "311" to find city service request data
- **Child Care**: Search for "Child Care cost" to find child care related datasets
- **COVID-19**: Search for "COVID" or "coronavirus" to find pandemic data
- **Traffic**: Search for "traffic" to find transportation datasets

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML, CSS, JavaScript (vanilla)
- **API**: Socrata Discovery API
- **Styling**: Custom CSS with modern gradient design

## Project Structure

```
socrata-api-data-search/
├── app.py              # Flask application and API routes
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── templates/
    └── index.html     # Main web interface
```

## Configuration

The application runs on `http://0.0.0.0:5000` by default. You can modify this in `app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
```

## Development

To run in development mode with auto-reload:

```bash
python app.py
```

The `debug=True` flag enables:
- Auto-reload on code changes
- Detailed error pages
- Interactive debugger

## Production Deployment

For production, use a WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## About Socrata

Socrata is a data platform used by governments and organizations to share open data. This application uses the Socrata Discovery API to search across all available datasets.

