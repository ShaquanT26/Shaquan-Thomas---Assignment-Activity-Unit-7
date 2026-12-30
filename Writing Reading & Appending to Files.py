feedback_list = [
    "The presenter was great but the room was cold.",
    "The workshop was informative and useful.",
    "The presentation was clear and engaging."
]

with open("feedback.txt", "w", encoding="utf-8") as file:
    for feedback in feedback_list:
        file.write(feedback + "\n")

print("Feedback saved successfully.")

print("\nOriginal Feedback:")

with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

new_feedback = "The activities were great and enjoyable."

with open("feedback.txt", "a", encoding="utf-8") as file:
    file.write(new_feedback + "\n")

print("\nUpdated Feedback List:")

with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())