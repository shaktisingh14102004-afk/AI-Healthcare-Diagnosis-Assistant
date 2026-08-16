from symptom_engine import normalize_symptoms

# Educational pattern library only. These are not validated clinical diagnostic rules.
PATTERNS = {
    "Influenza-like illness": {
        "symptoms": {"fever", "cough", "fatigue", "body ache", "headache"},
        "weight": 1.0,
    },
    "Common cold / upper respiratory pattern": {
        "symptoms": {"cough", "sore throat", "runny nose", "headache", "fatigue"},
        "weight": 0.9,
    },
    "Gastrointestinal illness pattern": {
        "symptoms": {"nausea", "vomiting", "diarrhea", "abdominal pain", "fatigue"},
        "weight": 1.0,
    },
    "Respiratory illness pattern": {
        "symptoms": {"cough", "shortness of breath", "fever", "fatigue"},
        "weight": 1.0,
    },
    "Viral rash illness pattern": {
        "symptoms": {"fever", "rash", "headache", "fatigue", "body ache"},
        "weight": 0.9,
    },
}

def assess(data):
    symptoms = normalize_symptoms(data["symptoms"])
    results = []

    for condition, pattern in PATTERNS.items():
        matched = symptoms.intersection(pattern["symptoms"])
        raw = len(matched) / len(pattern["symptoms"])
        score = round(raw * 100 * pattern["weight"])
        if score > 0:
            results.append({
                "condition": condition,
                "score": min(score, 100),
                "matched_symptoms": sorted(matched),
            })

    results.sort(key=lambda x: x["score"], reverse=True)

    return {
        "possible_conditions": results[:3],
        "top_pattern": results[0]["condition"] if results else "No clear pattern",
    }
