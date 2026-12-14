
import datetime

# Memory to store previous questions
memory = []

def student_agent(question):
    question = question.lower()

    # Feature 1: Greeting
    if "hello" in question or "hi" in question:
        return "Hello! Welcome to AI Student Assistant."

    # Feature 2: College timing
    elif "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."

    # Feature 3: Date and time
    elif "date" in question or "time" in question:
        return str(datetime.datetime.now())

    # Feature 4: Help
    elif "help" in question:
        return "You can ask about timing, assignments, placements and exams."

    # Feature 5: Memory
    elif "history" in question:
        return str(memory)

    else:
        return "Sorry, I need more information."


print("AI STUDENT ASSISTANT")
print("Type 'exit' to stop.")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    memory.append(user_input)

    response = student_agent(user_input)
    print("Agent:", response)

  # 1. This program creates an AI Student Assistant using Python.
# 2. It accepts questions from students and converts them into lowercase.
# 3. It provides answers about college timings, assignments, placements and exams.
# 4. It greets users when they type Hello or Hi.
# 5. It displays the current date and time using the datetime module.
# 6. It stores previous questions using a memory list and displays them when asked for history.
# 7. It provides a help option to show available topics.
# 8. The program continues running until the user types "exit".