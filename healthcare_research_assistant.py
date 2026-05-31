# AI Healthcare Research Assistant
# Beginner Python project by Ruth Okorley
# Purpose: Classify healthcare research notes into major public-health themes.

research_notes = [
    "Chronic stress and allostatic load may contribute to higher inflammation and long-term disease risk.",
    "Biomarkers such as C-reactive protein, blood pressure, cholesterol, and glucose can reflect physiological burden.",
    "Black women may experience health disparities linked to socioeconomic inequality, stress exposure, and healthcare access.",
    "Mortality risk can be influenced by chronic disease, inflammation, cardiovascular risk, and social determinants of health.",
    "Socioeconomic status, income, education, and neighborhood environment can shape health outcomes over time."
]

theme_keywords = {
    "Chronic Stress / Allostatic Load": ["stress", "allostatic", "burden"],
    "Biomarkers / Inflammation": ["biomarkers", "protein", "blood pressure", "cholesterol", "glucose", "inflammation"],
    "Health Disparities": ["disparities", "inequality", "access", "black women"],
    "Mortality / Chronic Disease": ["mortality", "disease", "cardiovascular", "risk"],
    "Socioeconomic Factors": ["socioeconomic", "income", "education", "neighborhood"]
}

theme_counts = {}

for theme in theme_keywords:
    theme_counts[theme] = 0

print("AI HEALTHCARE RESEARCH ASSISTANT")
print("--------------------------------")
print("Research Notes Analyzed:", len(research_notes))
print()

for note_number, note in enumerate(research_notes, start=1):
    print(f"Note {note_number}:")
    print(note)
    print("Themes Found:")

    note_lower = note.lower()
    found_theme = False

    for theme, keywords in theme_keywords.items():
        for keyword in keywords:
            if keyword.lower() in note_lower:
                print(f"- {theme}")
                theme_counts[theme] += 1
                found_theme = True
                break

    if not found_theme:
        print("- No theme identified")

    print()

print("OVERALL THEME SUMMARY")
print("---------------------")

for theme, count in theme_counts.items():
    print(f"{theme}: {count}")

with open("research_summary.txt", "w") as file:
    file.write("AI HEALTHCARE RESEARCH ASSISTANT SUMMARY\n")
    file.write("----------------------------------------\n")
    file.write(f"Research notes analyzed: {len(research_notes)}\n\n")

    file.write("Theme Counts:\n")
    for theme, count in theme_counts.items():
        file.write(f"{theme}: {count}\n")

    file.write("\nProject Purpose:\n")
    file.write("This beginner Python project classifies healthcare research notes into public-health themes using keyword matching and structured text analysis.\n")

print()
print("Summary saved to research_summary.txt")