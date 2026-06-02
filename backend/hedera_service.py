import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

HEDERA_TESTNET_URL = "https://testnet.mirrornode.hedera.com"

def submit_to_hedera(proposal_id: int, result: str, votes_for: int, votes_against: int):
    """
    Simule la soumission d'un résultat DAO sur Hedera HCS.
    En production, utiliser le SDK Hedera officiel.
    """
    try:
        message = {
            "proposal_id": proposal_id,
            "result": result,
            "votes_for": votes_for,
            "votes_against": votes_against
        }
        
        # Simulation - En prod remplacer par SDK Hedera
        print(f"[HEDERA] Submitting to HCS: {json.dumps(message)}")
        
        # Return simulated topic ID
        topic_id = f"0.0.{proposal_id + 1000}"
        return topic_id
        
    except Exception as e:
        print(f"[HEDERA ERROR] {str(e)}")
        return None