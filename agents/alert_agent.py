def generate_alert(probability):

    if probability >= 80:
        return "🚨 Critical Alert: Immediate maintenance required."

    elif probability >= 60:
        return "⚠ High Risk Alert: Schedule maintenance soon."

    elif probability >= 40:
        return "🟡 Medium Risk Alert: Monitor equipment closely."

    else:
        return "✅ Equipment operating normally."