def get_recommendation(data, result):
    symptoms = set(data["symptoms"])
    red_flags = []

    if "chest pain" in symptoms:
        red_flags.append("Chest pain")
    if "shortness of breath" in symptoms:
        red_flags.append("Shortness of breath")
    if data["severity"] == "Severe":
        red_flags.append("Severe overall symptoms")

    urgent = len(red_flags) > 0

    if urgent:
        level = "Prompt professional evaluation"
        message = (
            "Because a red-flag symptom was selected, seek prompt medical evaluation. "
            "If symptoms are severe, rapidly worsening, or you feel unsafe, use your local "
            "emergency medical service."
        )
    elif data["duration_days"] >= 7:
        level = "Medical consultation recommended"
        message = (
            "Symptoms lasting a week or longer should be reviewed by a qualified healthcare "
            "professional, especially if they are not improving."
        )
    else:
        level = "Monitor and consider consultation"
        message = (
            "Monitor your symptoms, maintain appropriate hydration/rest where suitable, "
            "and consider contacting a qualified healthcare professional if symptoms persist "
            "or worsen."
        )

    return {
        "urgent": urgent,
        "level": level,
        "message": message,
        "red_flags": red_flags,
    }
