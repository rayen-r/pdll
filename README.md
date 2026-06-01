# Aegis: Ethereum Fraud Detection Center

Aegis is an end-to-end, production-grade Machine Learning pipeline and real-time visual dashboard designed to detect fraudulent Ethereum addresses. Using historical blockchain transaction metrics and ERC20 token dynamics, the system trains a highly precise Random Forest model to instantly assess threat ratios and flag high-risk actors.

---

## 🚀 Quick Start

Ensure you have the required dependencies installed (only `pandas`, `numpy`, and `scikit-learn` are needed; the web server uses Python's **built-in** standard libraries!):

```bash
pip install pandas numpy scikit-learn
```

### 1. Launch the Interactive Web Dashboard
Run the zero-dependency web server:
```bash
python app.py
```
Open your browser and navigate to:
👉 **[http://localhost:8080](http://localhost:8080)**

### 2. Verify Predict Integration
Run the automated validation suite to test legitimate, fraudulent, and out-of-distribution inputs:
```bash
python test_predict.py
```

### 3. Re-train the Model
To re-run the exploratory data analysis, evaluate training metrics, and regenerate serialization assets:
```bash
python train.py
```

---

## 📁 Project Architecture & Components

```
pdl/
├── archive/
│   └── transaction_dataset.csv   # Dataset containing 9,841 transaction profiles
├── train.py                     # Training pipeline (EDA, cleaning, training, evaluation)
├── predict.py                   # Production inference engine (handles data cleaning & unseen labels)
├── test_predict.py              # Automated integration & boundary testing script
├── app.py                       # Zero-dependency Python standard library HTTP server
├── index.html                   # High-fidelity glassmorphic frontend UI
├── fraud_model.pkl              # Serialized RandomForestClassifier model
├── encoders.pkl                 # Serialized LabelEncoders & feature list config
└── README.md                    # Project documentation
```

### Flow Diagram
```
        [transaction_dataset.csv]
                   │
                   ▼ (Train/Test Split)
              [train.py]
                   │
                   ▼ (Generates Assets)
      [fraud_model.pkl] & [encoders.pkl]
                   │
         ┌─────────┴─────────┐
         ▼ (Loads Assets)    ▼ (Serves Static Web UI)
    [predict.py]        [app.py Web Server]
         │                   │
         │ (Risk API)        │ (Localhost:8080)
         └─────────┬─────────┘
                   ▼
             [index.html]
```

---

## 🎨 The Interactive Frontend (`index.html`)

The frontend is a premium, glassmorphic dark-mode web application designed to visually demonstrate the ML model's capabilities in a user-friendly, engaging console. 

### Key Visual Features:
1. **Glassmorphism Aesthetic**: Sleek translucent panels (`backdrop-filter: blur(16px)`) rendered against a deep cosmic void background `#080B11` with glowing electric-indigo and rose accents.
2. **One-Click Quick Templates**: To save users from entering all 47 fields manually, two card buttons pull real transaction rows directly from the dataset. Clicking **"Legitimate Address"** or **"Fraudulent Address"** instantly populates the form controls.
3. **Animated Threat Gauge**: An SVG-powered circular speedometer dial that dynamically charges from safe emerald teal (`0%`) to high-danger rose crimson (`100%`) alongside an descriptive classification badge and summary explanation.
4. **Dynamic Feature Importance Panel**: Reads `/model-info` on startup to automatically render a CSS-animated bar chart illustrating the top 20 model drivers sorted by random forest feature importances.
5. **Wallet Feature Control Center**: Collapsible accordions dividing the 47 inputs into logical groupings:
   * **ETH Activity Timeframe & Frequencies**: Timestamps and transaction counts.
   * **ETH Value Metrics**: Transactions bounds and cumulative sums in Ether.
   * **ERC20 Token Dynamics**: Generic counts and address counts.
   * **ERC20 Values & Token Identifiers**: Token bounds and category selections.

---

## 🛠️ Production-Ready Engineering Details

### 1. Robust Categorical Encoder Mapping
Standard Scikit-Learn `LabelEncoder` raises a `ValueError` if encountered with an unseen category during production inference. To resolve this, `predict.py` implements a fallback rule:
* If the web form submits a novel token symbol unseen in training data (e.g., `SUPER_RARE_COIN`), the inference engine checks if `"Unknown"` is in the encoder's fitted classes.
* It maps the unseen category to `"Unknown"`, allowing error-free, uninterrupted predictive execution in production.

### 2. Zero-Dependency Web Server
`app.py` is built completely on top of Python's built-in `http.server.SimpleHTTPRequestHandler` library. Subclassing this allows us to expose custom REST API endpoints (`/predict`, `/sample-data`, `/model-info`) while serving the visual static dashboard on the same port.

---

## 📊 Model Training Results

* **Accuracy:** `98.98%`
* **Precision:** `100.00%` (The model produced zero False Positives in the test split)
* **Recall:** `95.41%` (Correctly flagged 416 out of 436 active frauds)
* **ROC AUC:** `0.9989`

### Top Decision Drivers:
1. `ERC20 most sent token type` (18.52% importance)
2. `ERC20_most_rec_token_type` (18.13% importance)
3. `Time Diff between first and last (Mins)` (7.33% importance)
