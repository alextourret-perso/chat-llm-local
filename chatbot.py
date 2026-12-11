from ollama import chat
from ollama import ResponseError
import httpx

PROMPT_SYSTEME = "Réponds de maniére concise et en français aux questions posées. Si tu ne sais pas, dit simplement « je ne sais pas » plutôt que d'inventer."
MODELE = "gemma3:4b"



def ajout_reponse_modele(reponse, historique_message):
    historique_message.append({"role":"assistant", "content":reponse})
    

def creation_question_modele(question, historique_message):
    if historique_message == []:
        historique_message.append({"role":"system", "content":PROMPT_SYSTEME})
    
    historique_message.append({"role":"user","content":question})
    
    return historique_message    



def main():
    historique = []
    while True :
        try:
            question = input("Vous : ")
            if question == "/bye":
                break
            elif question == "/historique":
                for message in historique:
                    if message["role"] != 'system':
                        print(f"{message['role']}:{message['content']}")
            elif question == "/reset":
                historique = []
            else:
                try:
                    if question.strip():
                        historique = creation_question_modele(question=question, historique_message=historique)
                        reponse = ""
                        debut = True
                        for morceau in chat(model=MODELE, messages=historique, stream=True):
                            reponse += morceau['message']['content']
                            if debut == True:
                                print('Assistant :', end="")
                                debut = False
                            print(f"{morceau['message']['content']}", end="", flush= True)
                        print()
                        ajout_reponse_modele(reponse=reponse, historique_message=historique)
                except ConnectionError:
                    historique.pop()
                    print("Impossible d'établir la connexion à Ollama")
                except httpx.ConnectError as e:
                    historique.pop()
                    print(f"Impossible d'établir la connexion à Ollama : {e}")
                except ResponseError as e:
                    historique.pop()
                    if e.status_code == 404:
                        print(f"l'erreur 404:{e.error}")
                    else:
                        print(f"Erreur: {e.error}")
        except KeyboardInterrupt:
            print("Arrêt du chat par l'utilisateur")
            break

        
            

if __name__ == "__main__":
    main()