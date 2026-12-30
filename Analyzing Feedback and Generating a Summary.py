try:
    with open("feedback.txt", "r", encoding="utf-8") as file:
        feedback_entries = file.readlines()

    total_feedback = len(feedback_entries)
    great_count = 0

    for line in feedback_entries:
        if "great" in line.lower():
            great_count += 1

    print("Feedback analysis completed.")

except FileNotFoundError:
    print("File not found. Please create feedback.txt first.")

except PermissionError:
    print("Permission denied. Close the file and try again.")

with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("=== Workshop Feedback Summary ===\n")
    file.write(f"Total Feedback: {total_feedback}\n")
    file.write(f"Mentions of 'Great': {great_count}\n")

print("\n=== Workshop Feedback Summary ===")
print(f"Total Feedback: {total_feedback}")
print(f"Mentions of 'Great': {great_count}")