from datetime import datetime

def collect_assessment(age, sex, duration, symptoms, severity, history):
    return {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "age": int(age),
        "sex": sex,
        "duration_days": int(duration),
        "symptoms": [s.lower().strip() for s in symptoms],
        "severity": severity,
        "history": [h.lower().strip() for h in history],
    }
