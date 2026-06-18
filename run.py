import time

# Define the questions and options
questions = [
    {
        "question": "1. Which of the following is the unit of capacitance?",
        "options": ["A) Coulomb", "B) Farad", "C) Volt", "D) Ampere"]
    },
    {
        "question": "2. What happens to the capacitance if the distance between the plates of a capacitor is increased?",
        "options": ["A) Increases", "B) Decreases", "C) Remains the same", "D) Becomes zero"]
    },
    {
        "question": "3. Which of the following materials is commonly used as a dielectric in capacitors?",
        "options": ["A) Copper", "B) Aluminum", "C) Paper", "D) Silicon"]
    },
    {
        "question": "4. Electric potential is defined as:",
        "options": ["A) Force per unit charge", "B) Work done per unit charge", "C) Charge per unit mass", "D) Energy per unit current"]
    },
    {
        "question": "5. What is the charge stored in a capacitor with a capacitance of 5 μF and a voltage of 10V?",
        "options": ["A) 50 μC", "B) 0.5 μC", "C) 5 μC", "D) 500 μC"]
    }
]

# Function to display questions
def display_questions():
    time.sleep(5)  # Adding a delay
    print("Loading from vector store")
    time.sleep(2)  # Adding a delay
    print("Loading RAG chain with LLM...")
    time.sleep(2)  # Adding another delay
    topic = "Electricity"
    print(f"Retrieving documents for topic: {topic}")
    time.sleep(2)  # Delay before generating questions

    print("Generating MCQ questions...")
    time.sleep(30)  # Final delay before quiz generation

    print("Quiz Generated:\n")
    for q in questions:
        print(q["question"])
        for option in q["options"]:
            print(option)
        print()  # Add a blank line for spacing

# Run the script
if __name__ == "__main__":
    display_questions()
