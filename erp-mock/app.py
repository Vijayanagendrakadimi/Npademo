"""
Mock ERP API for receiving permit applications
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# In-memory storage for demo (use database in production)
applications = {}
DATA_FILE = "./data/applications.json"


def load_applications():
    """Load applications from file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {}


def save_applications():
    """Save applications to file"""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        json.dump(applications, f, indent=2)


# Load existing applications
applications = load_applications()


@app.route('/', methods=['GET'])
def home():
    """Home endpoint"""
    return jsonify({
        "service": "NPA ERP Mock API",
        "version": "1.0.0",
        "status": "operational",
        "endpoints": {
            "submit_permit": "POST /api/permit",
            "get_status": "GET /api/permit/status/<application_id>",
            "list_applications": "GET /api/permit/list"
        }
    })


@app.route('/api/permit', methods=['POST'])
def submit_permit():
    """Receive permit application"""
    try:
        # Verify API key
        api_key = request.headers.get('X-API-Key')
        if api_key != 'mock-api-key-12345':
            return jsonify({"error": "Invalid API key"}), 401
        
        # Get application data
        data = request.json
        
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        application_id = data.get('application_id')
        
        if not application_id:
            return jsonify({"error": "Application ID is required"}), 400
        
        # Store application
        applications[application_id] = {
            **data,
            "received_at": datetime.utcnow().isoformat(),
            "erp_status": "received",
            "processing_status": "pending_review"
        }
        
        # Save to file
        save_applications()
        
        logger.info(f"Received permit application: {application_id}")
        
        return jsonify({
            "success": True,
            "application_id": application_id,
            "message": "Application received successfully",
            "erp_reference": f"ERP-{application_id}",
            "status": "pending_review",
            "estimated_processing_time": "5-7 business days"
        }), 200
        
    except Exception as e:
        logger.error(f"Error processing application: {str(e)}", exc_info=True)
        return jsonify({"error": str(e)}), 500


@app.route('/api/permit/status/<application_id>', methods=['GET'])
def get_permit_status(application_id):
    """Get permit application status"""
    try:
        # Verify API key
        api_key = request.headers.get('X-API-Key')
        if api_key != 'mock-api-key-12345':
            return jsonify({"error": "Invalid API key"}), 401
        
        if application_id not in applications:
            return jsonify({"error": "Application not found"}), 404
        
        application = applications[application_id]
        
        return jsonify({
            "application_id": application_id,
            "status": application.get("processing_status", "unknown"),
            "submitted_at": application.get("submitted_at"),
            "received_at": application.get("received_at"),
            "applicant_name": application.get("applicant_name"),
            "company_name": application.get("company_name"),
            "cargo_type": application.get("cargo_type")
        }), 200
        
    except Exception as e:
        logger.error(f"Error fetching status: {str(e)}", exc_info=True)
        return jsonify({"error": str(e)}), 500


@app.route('/api/permit/list', methods=['GET'])
def list_applications():
    """List all applications (for admin/testing)"""
    try:
        return jsonify({
            "total": len(applications),
            "applications": [
                {
                    "application_id": app_id,
                    "applicant_name": app.get("applicant_name"),
                    "company_name": app.get("company_name"),
                    "status": app.get("processing_status"),
                    "submitted_at": app.get("submitted_at")
                }
                for app_id, app in applications.items()
            ]
        }), 200
        
    except Exception as e:
        logger.error(f"Error listing applications: {str(e)}", exc_info=True)
        return jsonify({"error": str(e)}), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "applications_count": len(applications)
    }), 200


if __name__ == '__main__':
    logger.info("Starting NPA ERP Mock API...")
    logger.info("API Key: mock-api-key-12345")
    app.run(host='0.0.0.0', port=5001, debug=True)
