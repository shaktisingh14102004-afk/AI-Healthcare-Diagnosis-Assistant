def normalize_symptoms(symptoms):
    aliases = {
        "temperature": "fever",
        "high temperature": "fever",
        "breathlessness": "shortness of breath",
        "breathing difficulty": "shortness of breath",
        "stomach pain": "abdominal pain",
    }
    return {aliases.get(s.lower().strip(), s.lower().strip()) for s in symptoms}
