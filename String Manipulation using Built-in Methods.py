feedback = " THE SPEAKER WAS GREAT but THE ROOM WAS COLD "

cleaned_feedback = feedback.strip().lower()

print(cleaned_feedback)

cleaned_feedback = cleaned_feedback.replace(
    "speaker", "presenter"
)

cleaned_feedback = " ".join(cleaned_feedback.split())

print(cleaned_feedback)

final_feedback = cleaned_feedback.title()

print(f"Cleaned Feedback: {final_feedback}")