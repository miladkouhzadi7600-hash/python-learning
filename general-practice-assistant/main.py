# Educational prototype only. Do not use for real medical decisions.
SEVERITY_LABELS = {"1": "Mild (خفیف)", "2": "Moderate (متوسط)", "3": "Severe (شدید)"}

RED_FLAGS = [
    "chest pain", "difficulty breathing", "shortness of breath",
    "unconscious", "fainting", "severe bleeding", "stroke symptoms"
]

def contains_red_flag(symptoms: str) -> bool:
    text = symptoms.lower()
    return any(flag in text for flag in RED_FLAGS)

def general_guidance(severity: str) -> str:
    if severity == "1":
        return (
            "General guidance: monitor symptoms, rest as appropriate, and seek "
            "medical advice if symptoms persist, worsen, or new warning signs appear."
        )
    if severity == "2":
        return (
            "General guidance: arrange timely evaluation by a qualified clinician. "
            "The clinician should assess symptoms, history, and examination findings."
        )
    return (
        "Severe symptoms selected: seek urgent medical evaluation. "
        "If the patient may be in immediate danger, contact local emergency services."
    )

def main():
    print("=" * 55)
    print("AI General Practitioner Assistant — DEMO")
    print("Educational prototype only; no diagnosis or prescriptions.")
    print("=" * 55)

    patient_name = input("Demo patient name (use fictional data): ").strip()
    age = input("Age: ").strip()
    symptoms = input("Symptoms (English keywords help warning detection): ").strip()

    print("\nSeverity:")
    for key, label in SEVERITY_LABELS.items():
        print(f"  {key}. {label}")
    severity = input("Select severity (1/2/3): ").strip()

    if severity not in SEVERITY_LABELS:
        print("Invalid severity selection. Please restart and choose 1, 2, or 3.")
        return

    print("\n--- Demo visit summary ---")
    print(f"Patient: {patient_name or 'Not provided'}")
    print(f"Age: {age or 'Not provided'}")
    print(f"Symptoms: {symptoms or 'Not provided'}")
    print(f"Severity: {SEVERITY_LABELS[severity]}")

    if contains_red_flag(symptoms):
        print("\n!!! SAFETY ALERT !!!")
        print("Possible warning symptom detected in text.")
        print("Seek urgent medical evaluation; this demo cannot assess emergencies.")

    print("\n" + general_guidance(severity))
    print("\nNo diagnosis or medication has been generated.")
    print("A licensed clinician must review the case and decide next steps.")

if __name__ == "__main__":
    main()
