# Fraud Detection System (Applied Data Sciences)

An end-to-end fraud detection system applying machine learning to identify anomalous transactions. It features a scalable backend, real-time transaction simulation, a continuous feedback loop for dynamic model retraining, and an interactive frontend for analyzing results.

## 🌟 Key Features

- **Transaction Simulation:** Generates realistic, real-time synthetic transaction data to test the system.
- **Machine Learning Models:** Utilizes anomaly detection models (e.g., Isolation Forest, Local Outlier Factor) to score transactions and classify fraud.
- **Continuous Feedback Loop:** Analysts can review flagged transactions. Feedback is logged and used to automatically retrain and improve the model over time.
- **FastAPI Backend:** A robust, high-performance API to serve predictions, handle user data, and process feedback.
- **Streamlit Frontend:** An interactive dashboard for real-time monitoring and data visualization.
- **Feature Engineering:** Automated pipeline to extract meaningful temporal and behavioral features from raw transaction logs.

## 🏗️ Project Architecture

```text
├── backend/               # FastAPI application, feedback controllers, and retraining logic
├── frontend/              # Streamlit dashboard for data visualization and user interaction
├── models/                # Machine learning model definitions, training scripts, and serialized models (*.pkl)
├── utils/                 # Helper functions, including the feature engineering pipeline (features.py)
├── run_simulation.py      # Generates synthetic data and simulates active transactions
├── run_tests.py           # Unit and integration test suite
├── export_user_data.py    # Utility script to extract and export user/transaction history
└── config.py              # Central configuration settings for the system
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- [Git](https://git-scm.com/)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/saivedulapurapu/UserSpecified_FraudDetector.git
   cd UserSpecified_FraudDetector
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows use: venv\Scripts\activate
   # On macOS/Linux use: source venv/bin/activate
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: Ensure standard libraries for this project like `fastapi`, `uvicorn`, `streamlit`, `scikit-learn`, `pandas`, and `numpy` are installed).*

### 🛠️ How to Run the System

Follow these steps in order to start the complete pipeline:

1. **Clean up old database (Optional):**
   If you want to start fresh, delete the existing SQLite `.db` files (like `user_profiles.db` or `transaction_history.db`) in the root or `backend/` directory.

2. **Run the Simulation:**
   Generates baseline simulation data for the fraud detection workflow.
   ```bash
   python run_simulation.py
   ```

3. **Train the Initial Model:**
   Trains the base fraud detection model on the newly generated simulation data.
   ```bash
   python models/train.py
   ```

4. **Start the Backend API:**
   Launch the FastAPI server that handles predictions and feedback routing.
   ```bash
   uvicorn backend.main:app --reload
   ```
   *(The backend typically runs on `http://localhost:8000`. You can access the interactive API docs at `http://localhost:8000/docs`)*

5. **Start the Frontend Dashboard:**
   Open a new terminal window and launch the Streamlit app.
   ```bash
   streamlit run frontend/app.py
   ```
   *(The dashboard will be available at `http://localhost:8501`)*

## 🔄 The Feedback & Retraining Loop

One of the core features of this system is its ability to adapt:
1. The backend API scores new transactions.
2. Suspicious transactions are flagged on the frontend.
3. An analyst provides **Feedback** (True Positive / False Positive).
4. The feedback is captured by the endpoints defined in `backend/feedback.py`.
5. Periodically or triggered manually, `backend/retrain.py` updates the active machine learning models with the newly classified data, improving accuracy and reducing false positives over time.

## 🧪 Testing

To ensure system reliability, run the automated test suite:
```bash
python run_tests.py
```
This runs validations across the feature engineering pipeline, backend endpoints, and simulation logic.
