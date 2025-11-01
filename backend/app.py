from flask import Flask
from flask_cors import CORS
from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
app.config['MONGO_URI'] = os.getenv('MONGO_URI', 'mongodb://localhost:27017/weddingtemplates')

# Enable CORS
CORS(app, origins=os.getenv('CORS_ORIGINS', 'http://localhost:3000').split(','))

# MongoDB connection
try:
    mongo_client = MongoClient(app.config['MONGO_URI'])
    db = mongo_client[os.getenv('MONGO_DATABASE', 'weddingtemplates')]
    print("✅ Connected to MongoDB")
except Exception as e:
    print(f"❌ MongoDB connection error: {e}")

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        # Check MongoDB connection
        mongo_client.admin.command('ping')
        return {
            'status': 'healthy',
            'database': 'connected'
        }, 200
    except Exception as e:
        return {
            'status': 'unhealthy',
            'error': str(e)
        }, 503

@app.route('/api', methods=['GET'])
def api_info():
    """API information endpoint"""
    return {
        'message': 'Wedding Templates API',
        'version': '1.0.0',
        'status': 'running'
    }, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

