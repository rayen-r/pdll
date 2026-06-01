"""
Ethereum Fraud Detection Predict Verification Script
Author: Senior Machine Learning Engineer

This script imports 'predict_risk' from predict.py and tests the inference pipeline with:
  1. A legitimate address profile sampled from the dataset (expected prediction: 0)
  2. A fraudulent address profile sampled from the dataset (expected prediction: 1)
  3. An out-of-distribution profile containing unseen categorical tokens (tests robust category fallback)
"""

import os
import pandas as pd
from predict import predict_risk

def run_tests():
    print("=" * 60)
    print("        VERIFYING PRODUCTION PREDICTION PIPELINE (`predict.py`)       ")
    print("=" * 60)
    
    # 1. Load the dataset to sample test rows
    dataset_path = r"c:\Users\rayen\Desktop\pdl\archive\transaction_dataset.csv"
    if not os.path.exists(dataset_path):
        print(f"[ERROR] Dataset not found at {dataset_path}")
        return
        
    df = pd.read_csv(dataset_path)
    
    # 2. Get a legitimate transaction record (FLAG == 0)
    legit_rows = df[df['FLAG'] == 0]
    if legit_rows.empty:
        print("[WARNING] No legitimate rows found in dataset to test.")
        legit_record = {}
    else:
        # Sample first record and convert to dict
        legit_record = legit_rows.iloc[0].to_dict()
        legit_address = legit_record.get('Address', 'Unknown')
        print(f"Sampled Legitimate Address Profile: {legit_address}")
        
    # 3. Get a fraudulent transaction record (FLAG == 1)
    fraud_rows = df[df['FLAG'] == 1]
    if fraud_rows.empty:
        print("[WARNING] No fraudulent rows found in dataset to test.")
        fraud_record = {}
    else:
        # Sample first record and convert to dict
        fraud_record = fraud_rows.iloc[0].to_dict()
        fraud_address = fraud_record.get('Address', 'Unknown')
        print(f"Sampled Fraudulent Address Profile: {fraud_address}\n")
        
    # Test Case 1: Predict Legitimate Profile
    if legit_record:
        print("--- Test Case 1: Legitimate Profile Inference ---")
        result = predict_risk(legit_record)
        print(f"  Input FLAG Label:  0")
        print(f"  Model Prediction:  {result['prediction']}")
        print(f"  Model Risk Score:  {result['risk_score']}")
        print(f"  Success: {'YES' if result['prediction'] == 0 else 'NO'}\n")
        
    # Test Case 2: Predict Fraudulent Profile
    if fraud_record:
        print("--- Test Case 2: Fraudulent Profile Inference ---")
        result = predict_risk(fraud_record)
        print(f"  Input FLAG Label:  1")
        print(f"  Model Prediction:  {result['prediction']}")
        print(f"  Model Risk Score:  {result['risk_score']}")
        print(f"  Success: {'YES' if result['prediction'] == 1 else 'NO'}\n")
        
    # Test Case 3: Robustness against Unseen Categories (OOD)
    print("--- Test Case 3: Out-of-Distribution (Unseen Token Symbols) Inference ---")
    custom_record = legit_record.copy() if legit_record else {}
    if custom_record:
        # Override tokens with completely novel strings unseen during training
        custom_record["ERC20 most sent token type"] = "SUPER_RARE_COIN_999"
        custom_record["ERC20_most_rec_token_type"] = "MAGIC_GLOWING_TOKEN"
        
        print("  Mutated Category Fields:")
        print("    - 'ERC20 most sent token type' -> 'SUPER_RARE_COIN_999' (Unseen)")
        print("    - 'ERC20_most_rec_token_type' -> 'MAGIC_GLOWING_TOKEN' (Unseen)")
        
        try:
            result = predict_risk(custom_record)
            print(f"  Model Prediction:  {result['prediction']}")
            print(f"  Model Risk Score:  {result['risk_score']}")
            print("  Success: YES (Engine processed unseen categories without error)\n")
        except Exception as e:
            print(f"  Success: NO (Inference crashed: {e})\n")
            
    print("=" * 60)
    print("                    VERIFICATION COMPLETED                     ")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
