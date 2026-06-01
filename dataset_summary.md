# Ethereum Transaction Fraud Detection Dataset Summary

This document provides a complete and structured overview of the dataset located at `archive/transaction_dataset.csv`. It is designed to be easily copied and pasted into any other Large Language Model (LLM) to instantly give it a precise, comprehensive understanding of the dataset's structure, attributes, data distributions, and target variables.

---

## 1. Dataset Overview

* **Goal:** Detect fraudulent Ethereum addresses based on their transaction history and token activity.
* **Problem Type:** Binary Classification (Supervised Learning).
* **Total Rows (Samples):** 9,841 unique Ethereum address profiles.
* **Total Columns (Features):** 51 features (including index and identifier columns).
* **Target Variable:** `FLAG`
  * `0` = **Non-fraudulent / Normal Address** (7,662 rows, **77.86%**)
  * `1` = **Fraudulent Address** (2,179 rows, **22.14%**)
  * *Note: The dataset exhibits moderate class imbalance, which must be addressed during model training (e.g., via class weights, SMOTE, or appropriate evaluation metrics like PR-AUC).*

---

## 2. Key Metadata & Data Cleaning Insights

1. **Identifiers (To Drop):**
   * `Unnamed: 0` (integer index, 100% unique)
   * `Index` (internal sequence number, 4,729 unique values)
   * `Address` (Ethereum public address string, e.g., `0x00009277775ac7d0...`. Almost 100% unique: 9,816 unique values).
2. **Missing Values (Nulls):**
   * **829 rows (8.42% of the dataset)** have missing values across all ERC20-related numeric columns (columns 26 through 48). This corresponds to addresses that have never interacted with ERC20 tokens. For modeling, these null values can be imputed with `0`.
   * **`ERC20 most sent token type`** has **2,697 missing values (27.41%)** because many addresses have received ERC20 tokens but never sent any.
   * **`ERC20_most_rec_token_type`** has **871 missing values (8.85%)**.
3. **Categorical / Text Columns:**
   * `Address` (Ethereum addresses, high-cardinality string)
   * `ERC20 most sent token type` (e.g., `None`, `XENON`, `Tronix`, `Cofoundit`)
   * `ERC20_most_rec_token_type` (e.g., `Numeraire`, `Livepeer Token`, `XENON`)
   * *All other columns are numeric (integers or floating-point numbers).*

---

## 3. Detailed Attribute Dictionary

The 51 columns in the dataset can be categorized into four primary groups:

### A. Metadata & Labels
| Column Name | Type | Description |
| :--- | :--- | :--- |
| `Unnamed: 0` | `int64` | Row index from the source extraction. |
| `Index` | `int64` | Arbitrary database index. |
| `Address` | `object` | The public Ethereum wallet address (`0x...`). Should be dropped for model training. |
| `FLAG` | `int64` | **Target label**: `0` for normal, `1` for fraudulent. |

### B. Ethereum (ETH) Transaction Frequencies & Temporal Patterns
| Column Name | Type | Description |
| :--- | :--- | :--- |
| `Avg min between sent tnx` | `float64` | Average time (in minutes) between consecutive sent transactions. |
| `Avg min between received tnx` | `float64` | Average time (in minutes) between consecutive received transactions. |
| `Time Diff between first and last (Mins)` | `float64` | The span of time (in minutes) between the very first and very last transaction (lifespan of active history). |
| `Sent tnx` | `int64` | Total number of transactions sent by the address. |
| `Received Tnx` | `int64` | Total number of transactions received by the address. |
| `Number of Created Contracts` | `int64` | Number of smart contracts created by this address. |
| `Unique Received From Addresses` | `int64` | Number of unique addresses from which this address received ETH. |
| `Unique Sent To Addresses` | `int64` | Number of unique addresses to which this address sent ETH. |
| `total transactions (including tnx to create contract)` | `int64` | Sum of all transactions (sent, received, and contract creations). |

### C. Ethereum (ETH) Value Metrics (in Ether)
| Column Name | Type | Description |
| :--- | :--- | :--- |
| `min value received` | `float64` | Minimum amount of ETH received in a single transaction. |
| `max value received ` | `float64` | Maximum amount of ETH received in a single transaction. |
| `avg val received` | `float64` | Average amount of ETH received per transaction. |
| `min val sent` | `float64` | Minimum amount of ETH sent in a single transaction. |
| `max val sent` | `float64` | Maximum amount of ETH sent in a single transaction. |
| `avg val sent` | `float64` | Average amount of ETH sent per transaction. |
| `min value sent to contract` | `float64` | Minimum amount of ETH sent to a contract address. |
| `max val sent to contract` | `float64` | Maximum amount of ETH sent to a contract address. |
| `avg value sent to contract` | `float64` | Average amount of ETH sent to a contract address. |
| `total Ether sent` | `float64` | Total cumulative ETH sent by the address. |
| `total ether received` | `float64` | Total cumulative ETH received by the address. |
| `total ether sent contracts` | `float64` | Total cumulative ETH sent to smart contracts. |
| `total ether balance` | `float64` | The net balance of the address (`total ether received - total ether sent`). |

### D. ERC20 Token Transaction & Value Metrics
*Note: These features capture token transfers (such as USDT, USDC, LINK, custom project tokens, etc.) which follow the ERC20 standard on the Ethereum blockchain.*

| Column Name | Type | Description |
| :--- | :--- | :--- |
| `Total ERC20 tnxs` | `float64` | Total count of ERC20 token transactions. |
| `ERC20 total Ether received` | `float64` | Total equivalent value of all ERC20 tokens received. |
| `ERC20 total ether sent` | `float64` | Total equivalent value of all ERC20 tokens sent. |
| `ERC20 total Ether sent contract` | `float64` | Total equivalent value of ERC20 tokens sent to contracts. |
| `ERC20 uniq sent addr` | `float64` | Count of unique addresses to which this address sent ERC20 tokens. |
| `ERC20 uniq rec addr` | `float64` | Count of unique addresses from which this address received ERC20 tokens. |
| `ERC20 uniq sent addr.1` | `float64` | Duplicated/similar count column from source dataset of unique sent token addresses. |
| `ERC20 uniq rec contract addr` | `float64` | Count of unique smart contract addresses for tokens received. |
| `ERC20 avg time between sent tnx` | `float64` | Average time (in minutes) between ERC20 token sent transactions. (Contains mostly constant values/0). |
| `ERC20 avg time between rec tnx` | `float64` | Average time (in minutes) between ERC20 token received transactions. (Contains mostly constant values/0). |
| `ERC20 avg time between rec 2 tnx` | `float64` | Average time between receiving consecutive ERC20 transactions. (Contains mostly constant values/0). |
| `ERC20 avg time between contract tnx` | `float64` | Average time between ERC20 smart contract interactions. (Contains mostly constant values/0). |
| `ERC20 min val rec` | `float64` | Minimum value of ERC20 token received in a single transaction. |
| `ERC20 max val rec` | `float64` | Maximum value of ERC20 token received in a single transaction. |
| `ERC20 avg val rec` | `float64` | Average value of ERC20 token received. |
| `ERC20 min val sent` | `float64` | Minimum value of ERC20 token sent in a single transaction. |
| `ERC20 max val sent` | `float64` | Maximum value of ERC20 token sent in a single transaction. |
| `ERC20 avg val sent` | `float64` | Average value of ERC20 token sent. |
| `ERC20 min val sent contract` | `float64` | Minimum value of ERC20 tokens sent to contract addresses. |
| `ERC20 max val sent contract` | `float64` | Maximum value of ERC20 tokens sent to contract addresses. |
| `ERC20 avg val sent contract` | `float64` | Average value of ERC20 tokens sent to contract addresses. |
| `ERC20 uniq sent token name` | `float64` | Count of unique names of ERC20 tokens sent. |
| `ERC20 uniq rec token name` | `float64` | Count of unique names of ERC20 tokens received. |
| `ERC20 most sent token type` | `object` | The token symbol/type sent most frequently (e.g. `Tronix`, `EOS`). |
| `ERC20_most_rec_token_type` | `object` | The token symbol/type received most frequently (e.g. `XENON`, `DATAcoin`). |

---

## 4. Key Recommendations for Downstream Models

If feeding this data into a Machine Learning pipeline:
1. **Drop Metadata:** `Unnamed: 0`, `Index`, and `Address` are unique keys and will cause massive overfitting if not dropped.
2. **Handle Null Values:** Fill null values in ERC20 numeric columns with `0` (since missing value means no ERC20 activity). For categorical columns like `ERC20 most sent token type` or `ERC20_most_rec_token_type`, impute with `'None'` or `'Unknown'`.
3. **Scaling & Skewness:** Blockchain transactions contain massive outliers (e.g., some wallets transfer millions of ETH, others transfer tiny fractions). Scaling features using robust scaling methods (like `RobustScaler` or log transformations `np.log1p`) is highly recommended.
4. **Collinearity:** Features like `total transactions` are highly correlated with the sum of `Sent tnx` and `Received Tnx`. Feature selection (or tree-based models like XGBoost/LightGBM which are robust to collinearity) should be utilized.
5. **Class Imbalance:** Use stratified splits and consider using `scale_pos_weight` in XGBoost/LightGBM, or optimizing for **F1-score / PR-AUC** rather than standard accuracy.
