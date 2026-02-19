from services.risk_model import predict_risk

def generate_response(text):
    score = predict_risk(text)

    if score > 50:
        return "I'm here for you. It sounds like you're going through something difficult. Want to talk about it?"
    return "That’s good to hear. Tell me more about your day."
