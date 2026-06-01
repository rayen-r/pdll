"""
Ethereum Fraud Detection Web Server
Author: Senior Machine Learning Engineer

A zero-dependency Python standard library HTTP server that serves the interactive web
dashboard, samples real transaction data dynamically from the dataset, and exposes the
predictive ML pipeline via a clean JSON API.
"""

import os
import json
import numpy as np
import pandas as pd
from http.server import SimpleHTTPRequestHandler, HTTPServer

from predict import predict_risk, load_pipeline_assets

PORT = 8080
DATASET_PATH = r"c:\Users\rayen\Desktop\pdl\archive\transaction_dataset.csv"

class FraudDetectionServer(SimpleHTTPRequestHandler):
    """
    Subclasses SimpleHTTPRequestHandler to serve index.html statically while
    implementing API routing for prediction, sample data fetching, and model specs.
    """
    
    def do_GET(self):
        # 1. API Endpoint: Get statistical model specs and feature importances
        if self.path == '/model-info':
            try:
                model, _, feature_names = load_pipeline_assets()
                importances = model.feature_importances_
                indices = np.argsort(importances)[::-1]
                
                top_features = []
                for i in range(min(20, len(feature_names))):
                    idx = indices[i]
                    top_features.append({
                        "rank": i + 1,
                        "name": feature_names[idx],
                        "importance": float(importances[idx])
                    })
                
                self._send_json({
                    "status": "success",
                    "total_features": len(feature_names),
                    "features": top_features
                })
            except Exception as e:
                self._send_error(500, f"Failed to load model details: {str(e)}")
                
        # 2. API Endpoint: Sample real legitimate and fraudulent profiles
        elif self.path == '/sample-data':
            try:
                if not os.path.exists(DATASET_PATH):
                    raise FileNotFoundError(f"Dataset not found at path: {DATASET_PATH}")
                    
                df = pd.read_csv(DATASET_PATH)
                
                # Fetch legitimate profile (FLAG == 0)
                legit_subset = df[df['FLAG'] == 0]
                legit_sample = {}
                if not legit_subset.empty:
                    # Clean NaN/Inf values so it's strictly compliant JSON
                    raw_dict = legit_subset.iloc[0].to_dict()
                    legit_sample = {
                        k: (None if pd.isna(v) or (isinstance(v, float) and (np.isinf(v) or np.isnan(v))) else v)
                        for k, v in raw_dict.items()
                    }
                    
                # Fetch fraudulent profile (FLAG == 1)
                fraud_subset = df[df['FLAG'] == 1]
                fraud_sample = {}
                if not fraud_subset.empty:
                    raw_dict = fraud_subset.iloc[0].to_dict()
                    fraud_sample = {
                        k: (None if pd.isna(v) or (isinstance(v, float) and (np.isinf(v) or np.isnan(v))) else v)
                        for k, v in raw_dict.items()
                    }
                    
                self._send_json({
                    "status": "success",
                    "samples": {
                        "legitimate": legit_sample,
                        "fraudulent": fraud_sample
                    }
                })
            except Exception as e:
                self._send_error(500, f"Failed to sample dataset rows: {str(e)}")
                
        # Default behavior: Serve static files (HTML, CSS, JS)
        else:
            super().do_GET()

    def do_POST(self):
        # 3. API Endpoint: Process real-time prediction POST requests
        if self.path == '/predict':
            try:
                content_length = int(self.headers.get('Content-Length', 0))
                if content_length == 0:
                    self._send_error(400, "Empty payload received.")
                    return
                    
                post_raw = self.rfile.read(content_length)
                payload = json.loads(post_raw.decode('utf-8'))
                
                # Delegate to prediction pipeline
                result = predict_risk(payload)
                
                self._send_json({
                    "status": "success",
                    "result": result
                })
            except Exception as e:
                self._send_error(500, f"Prediction engine error: {str(e)}")
        else:
            self._send_error(404, "Endpoint not found.")

    def _send_json(self, data: dict, status_code: int = 200):
        """
        Utility method to structure and write JSON responses.
        """
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        # Handle CORS for localized development testing
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def _send_error(self, status_code: int, message: str):
        """
        Utility method to write standardized JSON errors.
        """
        self._send_json({
            "status": "error",
            "message": message
        }, status_code)

    def do_OPTIONS(self):
        """
        Handles CORS preflight requests.
        """
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.end_headers()


def run_web_server():
    # Warm up ML pipeline and verify serialized models load correctly on startup
    print("Initializing Ethereum Threat Detection model pipeline...")
    try:
        load_pipeline_assets()
        print("Model assets loaded into memory successfully.")
    except Exception as e:
        print(f"[CRITICAL ERROR] Failed to load model assets: {e}")
        return

    # Create server instance
    server_address = ('', PORT)
    httpd = HTTPServer(server_address, FraudDetectionServer)
    
    print("=" * 60)
    print(f"      ETHEREUM FRAUD DETECTION DASHBOARD ONLINE AT:          ")
    print(f"               --> http://localhost:{PORT} <--               ")
    print("=" * 60)
    print("Press Ctrl+C to shut down server.\n")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down web server. Goodbye!")
        httpd.server_close()


if __name__ == "__main__":
    run_web_server()
