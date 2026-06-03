import os
import json
from datetime import datetime, timezone
from dotenv import load_dotenv
from hedera import (
    Client, AccountId, PrivateKey,
    TopicId, TopicMessageSubmitTransaction
)

load_dotenv()

def get_client():
    account_id = AccountId.fromString(os.getenv("HEDERA_ACCOUNT_ID"))
    private_key = PrivateKey.fromString(os.getenv("HEDERA_PRIVATE_KEY"))
    client = Client.forTestnet()
    client.setOperator(account_id, private_key)
    return client

def publish_dao_decision(transaction_id, proposal_id, risk_score, decision, votes_confirm, votes_reject):
    """
    Publie une décision DAO sur Hedera HCS.
    decision : "FRAUD_CONFIRMED" ou "FRAUD_REJECTED"
    Retourne (sequence_number, message_dict)
    """
    client = get_client()
    topic_id = TopicId.fromString(os.getenv("HEDERA_TOPIC_ID"))

    message = {
        "transaction_id": transaction_id,
        "proposal_id": proposal_id,
        "fraud_score": round(risk_score, 4),
        "decision": decision,
        "votes_confirm": votes_confirm,
        "votes_reject": votes_reject,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    response = (
        TopicMessageSubmitTransaction()
        .setTopicId(topic_id)
        .setMessage(json.dumps(message))
        .execute(client)
    )

    receipt = response.getReceipt(client)
    seq = receipt.topicSequenceNumber
    print(f"✅ Publié sur HCS — séquence #{seq}")
    return seq, message
