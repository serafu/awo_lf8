from db_connection import get_connection

conn = get_connection()
cur = conn.cursor()

questions = [

    # Geography (category_id = 1)

    (
        1,
        "Which continent is the largest?",
        "Africa",
        "Europe",
        "Asia",
        "North America",
        "C"
    ),

    (
        1,
        "Which language is spoken in Brazil?",
        "Spanish",
        "Portuguese",
        "French",
        "Italian",
        "B"
    ),

    (
        1,
        "What is the capital of Germany?",
        "Munich",
        "Frankfurt",
        "Hamburg",
        "Berlin",
        "D"
    ),

    (
        1,
        "What is the capital of France?",
        "Berlin",
        "Paris",
        "Madrid",
        "Rome",
        "B"
    ),

    (
        1,
        "How many continents exist?",
        "5",
        "6",
        "7",
        "8",
        "C"
    ),

    # History (category_id = 2)

    (
        2,
        "When was Goldman Sachs established?",
        "1869",
        "1895",
        "1901",
        "1914",
        "A"
    ),

    (
        2,
        "Who was the first President of the Weimar Republic?",
        "Paul von Hindenburg",
        "Friedrich Ebert",
        "Konrad Adenauer",
        "Otto von Bismarck",
        "B"
    ),

    (
        2,
        "Who invented the automobile?",
        "Henry Ford",
        "Karl Benz",
        "Nikola Tesla",
        "Rudolf Diesel",
        "B"
    ),

    (
        2,
        "Did some Civil War ships use cotton for armor?",
        "Yes",
        "No",
        "Only submarines",
        "Only British ships",
        "A"
    ),

    # Astronomy (category_id = 3)

    (
        3,
        "What planet is closest to the Sun?",
        "Venus",
        "Earth",
        "Mercury",
        "Mars",
        "C"
    ),

    (
        3,
        "How many colors are in a rainbow?",
        "5",
        "6",
        "7",
        "8",
        "C"
    ),

    # General Knowledge (category_id = 4)

    (
        4,
        "What color is pure water?",
        "Blue",
        "Green",
        "Colorless",
        "Yellow",
        "C"
    ),

    (
        4,
        "What color is Sonic the Hedgehog?",
        "Red",
        "Green",
        "Blue",
        "Yellow",
        "C"
    ),

    (
        4,
        "Which company created Xbox?",
        "Sony",
        "Nintendo",
        "Microsoft",
        "Sega",
        "C"
    ),

    (
        4,
        "Who is Mario's brother?",
        "Bowser",
        "Wario",
        "Yoshi",
        "Luigi",
        "D"
    ),

    (
        4,
        "Who is the CEO of Tesla?",
        "Tim Cook",
        "Elon Musk",
        "Jeff Bezos",
        "Mark Zuckerberg",
        "B"
    ),

    (
        4,
        "What is one main function of the human heart?",
        "Producing oxygen",
        "Filtering food",
        "Pumping blood",
        "Producing hormones",
        "C"
    )
]

for question in questions:

    cur.execute("""
        INSERT INTO questions (
            category_id,
            question_text,
            answer_a,
            answer_b,
            answer_c,
            answer_d,
            correct_answer
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, question)

conn.commit()

print(f"{len(questions)} questions inserted successfully!")

conn.close()
