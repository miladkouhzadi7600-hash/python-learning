# AI General Practitioner Assistant (Prototype)

A beginner-friendly Python project for learning GitHub and building a **clinical decision-support prototype** for a general-practice clinic.

## Safety
- Educational/demo prototype only; not for clinical use.
- It does not diagnose, prescribe, or replace a licensed clinician.
- No real patient information should be entered.
- Emergency warning signs prompt urgent evaluation.
- Any medication suggestion in future versions must be reviewed by a clinician and grounded in trusted medical sources.

## Current prototype
- Collects a demo patient's name, age, and symptoms.
- Allows severity selection (mild / moderate / severe).
- Displays cautious, general guidance and safety warnings.
- Stores no patient data.

## Run
Python 3.8+:
```bash
python main.py
```

## Planned roadmap
1. Console prototype
2. Patient record management using SQLite (demo data only)
3. Visit history and printable visit summary
4. Symptom guidance based on reviewed medical references
5. AI integration for summarizing notes (not autonomous diagnosis/prescribing)
6. User interface and privacy/security review
