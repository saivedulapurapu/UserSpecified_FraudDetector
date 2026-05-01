# risk stuff
riskAmt3x = 95
risk_amount_2x = 90
riskAmtScale = 25
riskTimeScale = 2
riskMlMultiplier = 200
riskThreshold = 80
riskyAmtRatio = 2.0
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# db paths
dbUserProfiles = os.path.join(BASE_DIR, 'user_profiles.db')
dbFeedback = os.path.join(BASE_DIR, 'transaction_feedback.db')
dbHistory = os.path.join(BASE_DIR, 'transaction_history.db')

# model and data
modelPath = os.path.join(BASE_DIR, 'models', 'model.pkl')
dataPath = os.path.join(BASE_DIR, 'data', 'creditcard.csv')

# backend url
backendUrl = "http://localhost:8000"

# this works
