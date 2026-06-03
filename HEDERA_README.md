# Module Blockchain Hedera — Membre 3

## Description
Ce module enregistre les décisions finales du vote DAO sur Hedera Consensus Service (HCS) Testnet.

## Configuration (.env)
HEDERA_ACCOUNT_ID=0.0.9092948
HEDERA_PRIVATE_KEY=<ta_clé>
HEDERA_TOPIC_ID=0.0.9124317
DATABASE_URL=sqlite:///./securedefi.db

## Lancer le backend
```bash
source venv/bin/activate
cd backend
uvicorn main:app --reload --port 8000
```

## Tester
```bash
# 1. Prédiction IA
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"address": "0xABC123", "data": {}}'

# 2. Voter 3 fois → déclenche Hedera
curl -X POST http://localhost:8000/dao/vote \
  -H "Content-Type: application/json" \
  -d '{"proposal_id": 1, "analyst": "membre1", "vote": true}'
```

## Vérifier sur HashScan
https://hashscan.io/testnet/topic/0.0.9124317
