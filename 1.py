def pvp_college_bot():
    info = {
        "name": "ChatGPT",
        "college": "PVP Senior College",
        "department": "Computer Science",
        "year": "3rd Year",
        "skills": "Python, AI, Machine Learning, Data Science",
        "hobbies": "Coding, Reading Tech Articles, Helping Students",
        "contact": "chatgpt@pvp.edu.in"
    }

    print("Hi! I am your PVP Senior College info bot.")
    print("Ask me about my details like 'name', 'college', 'department', 'year', 'skills', 'hobbies', 'contact'.")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("You: ").lower()

        if query == "exit":
            print("Bot: Goodbye! Have a great day at PVP Senior College!")
            break

        elif query in info:
            print(f"Bot: {query.capitalize()} - {info[query]}")

        else:
            print("Bot: Sorry, I don't have info on that.")
            print("Bot: Try asking about: name, college, department, year, skills, hobbies, contact.\n")


# run the bot
pvp_college_bot()
