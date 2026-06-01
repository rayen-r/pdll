"""
Ethereum Fraud Detection Training Pipeline
Author: Senior Machine Learning Engineer

This script loads, explores, cleans, processes, and trains a Random Forest Classifier
to detect fraudulent Ethereum addresses. The final trained model and encoders are
serialized for production inference.
"""

import os
import pickle
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

def run_exploratory_analysis(df: pd.DataFrame):
    """
    Performs and prints basic exploratory data analysis (EDA) of the raw dataframe.
    """
    print("=" * 60)
    print("      STEP 2: EXPLORATORY DATA ANALYSIS (RAW DATASET)      ")
    print("=" * 60)
    
    # 1. Dataset Shape
    print(f"Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")
    
    # 2. Class Distribution
    print("Class Distribution of FLAG (Target):")
    if 'FLAG' in df.columns:
        counts = df['FLAG'].value_counts()
        proportions = df['FLAG'].value_counts(normalize=True) * 100
        for val, cnt in counts.items():
            label = "Fraudulent" if val == 1 else "Legitimate"
            print(f"  - {label} ({val}): {cnt} rows ({proportions[val]:.2f}%)")
    else:
        print("  [ERROR] 'FLAG' column not found in raw dataset.")
    print()
    
    # 3. Missing Values
    print("Columns with Missing Values:")
    missing = df.isnull().sum()
    missing_cols = missing[missing > 0]
    if not missing_cols.empty:
        for col, count in missing_cols.items():
            pct = (count / len(df)) * 100
            print(f"  - {col}: {count} missing values ({pct:.2f}%)")
    else:
        print("  - None! No missing values found in raw dataset.")
    print()
    
    # 4. Feature Types
    print("Feature Type Summary:")
    types = df.dtypes.value_counts()
    for dtype, count in types.items():
        print(f"  - {dtype}: {count} columns")
    print("=" * 60 + "\n")


def clean_and_impute_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans raw DataFrame according to specific business rules:
      - Strips whitespace from column headers to prevent silent errors.
      - Drops ID and address metadata columns.
      - Imputes missing numeric ERC20 values with 0.
      - Imputes missing categorical ERC20 token types with 'Unknown'.
    """
    print("=" * 60)
    print("               STEP 3 & 4: DATA CLEANING & ENGINEERING       ")
    print("=" * 60)
    
    # Ensure column names are stripped of whitespace
    df.columns = df.columns.str.strip()
    
    # Drop unneeded columns
    cols_to_drop = ["Unnamed: 0", "Index", "Address"]
    existing_drops = [c for c in cols_to_drop if c in df.columns]
    print(f"Dropping metadata columns: {existing_drops}")
    df = df.drop(columns=existing_drops)
    
    # Identify numeric and categorical columns
    # Split based on data types
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(exclude=[np.number]).columns.tolist()
    
    # Remove the target column from scaling/imputation lists
    if 'FLAG' in numeric_cols:
        numeric_cols.remove('FLAG')
        
    print(f"Detected {len(numeric_cols)} numeric features and {len(categorical_cols)} categorical features.")
    
    # Impute missing numeric ERC20 columns with 0
    null_numeric_before = df[numeric_cols].isnull().sum().sum()
    df[numeric_cols] = df[numeric_cols].fillna(0)
    null_numeric_after = df[numeric_cols].isnull().sum().sum()
    print(f"Imputed numeric missing values: {null_numeric_before} -> {null_numeric_after} remaining")
    
    # Impute specific categorical columns
    target_categoricals = ["ERC20 most sent token type", "ERC20_most_rec_token_type"]
    for col in target_categoricals:
        if col in df.columns:
            null_count = df[col].isnull().sum()
            df[col] = df[col].fillna("Unknown")
            # Ensure everything in the column is converted to string for safe encoding
            df[col] = df[col].astype(str)
            print(f"Imputed categorical '{col}': {null_count} nulls filled with 'Unknown'")
            
    return df


def encode_categorical_features(df: pd.DataFrame, categorical_cols: list) -> tuple:
    """
    Encodes categorical features using LabelEncoder.
    Returns:
      - Transformed DataFrame
      - Dict containing the fitted encoders for production reuse
    """
    encoders = {}
    for col in categorical_cols:
        if col in df.columns:
            print(f"Encoding categorical column: {col}")
            le = LabelEncoder()
            # Fit and transform the column
            df[col] = le.fit_transform(df[col])
            encoders[col] = le
            
    return df, encoders


def evaluate_model(y_true, y_pred, y_prob):
    """
    Computes and prints standard classification metrics.
    """
    print("=" * 60)
    print("                  STEP 8: MODEL EVALUATION                 ")
    print("=" * 60)
    
    accuracy = accuracy_score(y_true, y_pred)
    precision = precision_score(y_true, y_pred, zero_division=0)
    recall = recall_score(y_true, y_pred, zero_division=0)
    f1 = f1_score(y_true, y_pred, zero_division=0)
    roc_auc = roc_auc_score(y_true, y_prob)
    
    print(f"Accuracy:    {accuracy:.6f}")
    print(f"Precision:   {precision:.6f}")
    print(f"Recall:      {recall:.6f}")
    print(f"F1 Score:    {f1:.6f}")
    print(f"ROC AUC:     {roc_auc:.6f}\n")
    
    print("Confusion Matrix:")
    cm = confusion_matrix(y_true, y_pred)
    print(f"  [[TN: {cm[0][0]:<5}  FP: {cm[0][1]:<5}]")
    print(f"   [FN: {cm[1][0]:<5}  TP: {cm[1][1]:<5}]]\n")
    
    print("Classification Report:")
    print(classification_report(y_true, y_pred, target_names=["Legitimate (0)", "Fraudulent (1)"], zero_division=0))
    print("=" * 60 + "\n")


def display_feature_importance(model, feature_names: list, top_n: int = 20):
    """
    Extracts and prints the top N most important features.
    """
    print("=" * 60)
    print(f"            STEP 9: TOP {top_n} FEATURE IMPORTANCE             ")
    print("=" * 60)
    
    importances = model.feature_importances_
    indices = np.argsort(importances)[::-1]
    
    for i in range(min(top_n, len(feature_names))):
        idx = indices[i]
        print(f"  {i+1:2d}. {feature_names[idx]:<45}: {importances[idx]:.6f}")
        
    print("=" * 60 + "\n")


def main():
    # Paths
    dataset_path = r"c:\Users\rayen\Desktop\pdl\archive\transaction_dataset.csv"
    model_path = "fraud_model.pkl"
    encoders_path = "encoders.pkl"
    
    print("=" * 60)
    print("      STEP 1: LOADING ETHEREUM FRAUD DETECTION DATASET      ")
    print("=" * 60)
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(f"Dataset not found at: {dataset_path}")
        
    df = pd.read_csv(dataset_path)
    print(f"Successfully loaded raw dataset from {dataset_path}\n")
    
    # 2. Run Exploratory Data Analysis
    run_exploratory_analysis(df)
    
    # 3. Clean and Impute
    df_cleaned = clean_and_impute_data(df)
    
    # 4. Feature Engineering (Encoding)
    categorical_cols = ["ERC20 most sent token type", "ERC20_most_rec_token_type"]
    df_processed, encoders = encode_categorical_features(df_cleaned, categorical_cols)
    
    # Double check that all columns are numeric
    non_numeric_cols = df_processed.select_dtypes(exclude=[np.number]).columns.tolist()
    if non_numeric_cols:
        print(f"[WARNING] Non-numeric columns remain: {non_numeric_cols}")
    else:
        print("Verification: All processed features are successfully numeric.\n")
        
    # 5. Split Dataset
    # X includes all processed features except the target 'FLAG'
    if 'FLAG' not in df_processed.columns:
        raise ValueError("Target column 'FLAG' is missing after preprocessing.")
        
    X = df_processed.drop(columns=['FLAG'])
    y = df_processed['FLAG']
    
    feature_names = X.columns.tolist()
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    print(f"Split dataset: Train size = {X_train.shape[0]}, Test size = {X_test.shape[0]}\n")
    
    # 6. Build RandomForestClassifier
    print("=" * 60)
    print("            STEP 6 & 7: TRAINING RANDOM FOREST MODEL        ")
    print("=" * 60)
    clf = RandomForestClassifier(
        n_estimators=300,
        max_depth=None,
        random_state=42,
        class_weight="balanced"
    )
    
    # 7. Train Model
    print("Fitting Random Forest Classifier (n_estimators=300, class_weight='balanced')...")
    clf.fit(X_train, y_train)
    print("Model training completed.\n")
    
    # 8. Evaluate
    y_pred = clf.predict(X_test)
    y_prob = clf.predict_proba(X_test)[:, 1] # Fraud probability
    evaluate_model(y_test, y_pred, y_prob)
    
    # 9. Feature Importance
    display_feature_importance(clf, feature_names, top_n=20)
    
    # 11 & 12. Save Trained Model and Encoders
    print("=" * 60)
    print("           STEP 11 & 12: SERIALIZING PIPELINE ASSETS        ")
    print("=" * 60)
    
    # Add features list to encoders dict so inference aligns column ordering exactly
    pipeline_assets = {
        'encoders': encoders,
        'feature_names': feature_names
    }
    
    print(f"Saving model to '{model_path}'...")
    with open(model_path, 'wb') as f:
        pickle.dump(clf, f)
        
    print(f"Saving encoders and feature configuration to '{encoders_path}'...")
    with open(encoders_path, 'wb') as f:
        pickle.dump(pipeline_assets, f)
        
    print("All assets successfully saved to disk. Pipeline complete!\n")


if __name__ == "__main__":
    main()
