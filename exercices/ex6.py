messages = []

while True :
    reponse = input("Saisir du texte ")
    if reponse == "/bye":
        break
    elif reponse == "/historique":
        for message in messages:
            print(f"{message["role"]}:{message["content"]}")
    else:
        messages.append({'role': 'user', 'content':reponse})
        reponse_bot = f"Je suis un faux chatbot, tu as dit : {reponse}"
        print(reponse_bot)
        messages.append({"role": "assistant", 'content':reponse_bot})