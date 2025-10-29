from flask import Flask, render_template, request, jsonify
import requests
import os
from urllib.parse import quote

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')

# API endpoints
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/weather', methods=['POST'])
def get_weather():
    try:
        city = request.json.get('city', '').strip()
        if not city or len(city) > 100:
            return jsonify({'error': 'Invalid city name'}), 400
        
        # Get coordinates
        geo_response = requests.get(
            GEOCODING_URL,
            params={'name': quote(city), 'count': 1},
            timeout=10
        )
        geo_response.raise_for_status()
        geo_data = geo_response.json()
        
        if not geo_data.get('results'):
            return jsonify({'error': 'City not found. Please try again.'}), 404
        
        location = geo_data['results'][0]
        lat, lon = location['latitude'], location['longitude']
        
        # Get weather
        weather_response = requests.get(
            WEATHER_URL,
            params={
                'latitude': lat,
                'longitude': lon,
                'current': 'temperature_2m,wind_speed_10m,wind_direction_10m'
            },
            timeout=10
        )
        weather_response.raise_for_status()
        weather_data = weather_response.json()
        
        current = weather_data['current']
        return jsonify({
            'city': location['name'],
            'country': location.get('country', ''),
            'temperature': current['temperature_2m'],
            'wind_speed': current['wind_speed_10m'],
            'wind_direction': current['wind_direction_10m'],
            'timestamp': current['time']
        })
        
    except requests.RequestException:
        return jsonify({'error': 'Weather service unavailable'}), 503
    except Exception:
        return jsonify({'error': 'An error occurred'}), 500
if __name__ == '__main__':
    try:
        # Use Waitress for Windows or production-like testing
        from waitress import serve
        serve(app, host='0.0.0.0', port=5000)
    except ImportError:
        # Fallback to Flask’s built-in dev server
        app.run(debug=True)