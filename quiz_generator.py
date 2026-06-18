def generate_mcq_prompt(topic: str, num_questions=5):
    return f"""
You are a quiz generator. Generate exactly {num_questions} multiple-choice questions on the topic: {topic}.

Each question must:
- Have four options labeled A, B, C, and D.
- Include the correct answer clearly indicated as "Answer: <option letter>".
- Format each question exactly like this:

Q1. Question?
A) Option 1
B) Option 2
C) Option 3
D) Option 4
Answer: <Correct Option Letter>

Repeat this for all {num_questions} questions.
Do not add explanations or extra text.
"""
