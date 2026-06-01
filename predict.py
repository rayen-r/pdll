"""
Ethereum Fraud Detection Production-Ready Prediction Engine
Author: Senior Machine Learning Engineer

This script provides robust prediction utilities for checking if an Ethereum address
profile is fraudulent based on serialized pipeline assets.
It implements:
  - Dynamic loading of trained RandomForestClassifier and categorical encoders
  - Safe category mapping for unseen token symbols during inference
  - Column alignment and default imputation
  - A clean dictionary output format representing predictions and risk scores
"""

import os
import pickle
import pandas as pd
import numpy as np

# Global variables for caching model assets in memory
_MODEL = None
_ENCODERS = None
_FEATURE_NAMES = None

def load_pipeline_assets(model_path: str = "fraud_model.pkl", assets_path: str = "encoders.pkl"):
    """
    Loads and caches model and encoder assets in memory.
    """
    global _MODEL, _ENCODERS, _FEATURE_NAMES
    
    if _MODEL is None or _ENCODERS is None or _FEATURE_NAMES is None:
        # Resolve absolute paths relative to current script to prevent execution directory bugs
        base_dir = os.path.dirname(os.path.abspath(__file__))
        resolved_model_path = os.path.join(base_dir, model_path)
        resolved_assets_path = os.path.join(base_dir, assets_path)
        
        if not os.path.exists(resolved_model_path):
            raise FileNotFoundError(f"Model file not found at: {resolved_model_path}")
        if not os.path.exists(resolved_assets_path):
            raise FileNotFoundError(f"Encoders configuration file not found at: {resolved_assets_path}")
            
        with open(resolved_model_path, 'rb') as f:
            _MODEL = pickle.load(f)
            
        with open(resolved_assets_path, 'rb') as f:
            assets = pickle.load(f)
            _ENCODERS = assets['encoders']
            _FEATURE_NAMES = assets['feature_names']
            
    return _MODEL, _ENCODERS, _FEATURE_NAMES


def predict_risk(record: dict) -> dict:
    """
    Predicts if an Ethereum transaction record represents fraudulent activity.
    
    Parameters:
      - record (dict): Key-value pairs representing features of a transaction profile.
      
    Returns:
      - dict: A dictionary with 'prediction' (0 or 1) and 'risk_score' (float: 0.0 - 1.0).
    """
    # 1. Load trained model assets
    model, encoders, feature_names = load_pipeline_assets()
    
    # 2. Normalize input keys by stripping whitespaces and converting to a standard dict
    clean_record = {str(k).strip(): v for k, v in record.items()}
    
    # 3. Clean and construct a single-row DataFrame
    processed_row = {}
    
    # Categorical fields targeting robust LabelEncoder transformations
    categorical_cols = ["ERC20 most sent token type", "ERC20_most_rec_token_type"]
    
    for col in feature_names:
        # A. Handle categorical columns
        if col in categorical_cols:
            val = clean_record.get(col, None)
            
            # Fill missing or nulls with "Unknown"
            if val is None or (isinstance(val, float) and np.isnan(val)) or str(val).strip() == "":
                val = "Unknown"
            else:
                val = str(val).strip()
                
            # Perform safe LabelEncoding. If label is unseen in training, map to "Unknown".
            le = encoders.get(col)
            if le is not None:
                if val not in le.classes_:
                    # Fallback to "Unknown" if it's a fitted class, else fallback to first class element
                    val = "Unknown" if "Unknown" in le.classes_ else le.classes_[0]
                
                # Transform value to integer class index
                processed_row[col] = int(le.transform([val])[0])
            else:
                # Fallback numeric default if encoder is somehow missing
                processed_row[col] = 0
                
        # B. Handle numerical columns
        else:
            val = clean_record.get(col, 0)
            # Impute missing/NaN numerical fields with 0
            if val is None or (isinstance(val, float) and np.isnan(val)):
                processed_row[col] = 0.0
            else:
                try:
                    processed_row[col] = float(val)
                except ValueError:
                    # Fallback to 0 if float conversion fails
                    processed_row[col] = 0.0
                    
    # 4. Form DataFrame and enforce strict feature column ordering matching training schema
    X_inference = pd.DataFrame([processed_row])[feature_names]
    
    # 5. Model Inference
    prediction = int(model.predict(X_inference)[0])
    risk_score = float(model.predict_proba(X_inference)[0, 1])
    
    return {
        "prediction": prediction,
        "risk_score": round(risk_score, 6)
    }


# Optional verification block if script is run directly
if __name__ == "__main__":
    print("Ethereum predict.py module initialized.")
    try:
        # Load assets directly to verify validity
        load_pipeline_assets()
        print("Pipeline assets loaded successfully into memory.")
    except Exception as e:
        print(f"[WARNING] Could not load model assets directly. Details: {e}")
