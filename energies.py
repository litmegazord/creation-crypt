from data.utils import typewriter, border, break_line, pause_animation, confirm, screen_clear

from systems.tutorials import check_tutorial_complete, show_tutorial, offer_tutorial

from systems.cadmus import Cadmus
cadmus = Cadmus()

import random
#===================================================================================
#CHAT FUNCTIONS, LISTS, AND LOGIC
#===================================================================================
yes_check = ["yes", "y", "ye", "yuh", "sure", "absolutely", "definitely", "of course", "affirmative", "indeed", "certainly", "aye", "yeah"]

no_check = ["no", "n", "nah", "nope", "negative", "not really", "i dont think so", "nay", "naur", "dont really know", "neigh", "not sure"]

cad_nolike = ["idiot", "stupid", "shut up", "bitch", "moron", "loser", "dumb", "fool", "hate you", "fuck you", "dumbass"]

cad_dolike = ["love you", "please", "thanks", "thank you", "youre amazing"]

quit_check = ["quit", "exit", "q", "leave", "im done", "peace"]


ponder_phrases = ["Hmm...", "Let me think...", "How about...", "Maybe we go with...", "Perhaps...", "I'm thinking...", "Let's see...", "I'm thinking we try...", "Let's try...", "Maybe try..."]

hellos = ["hey", "hello", "hi", "sup", "whats up", "what up", "yo", "yur", "what it do", "whats good", "what good", "whats going on"]

chat_patterns = {
    "greetings":{
        "keywords":[],
},
    "feelings":{
        "good_keywords":{
            "you look cool":[]
                },
        "bad_keywords":[],

},
    "inquiries":{
        "color_keywords":["favorite color", "favourite colour",]
},
    "unlocks":{
        "unlock_keywords":[]
},

        }

cadmus_queries = {
    "personal":[],
    "self":[],
    "funfact":[],
    "other":[],

}

class Chatty:
    def chat_opener():
            typewriter("\nOh you want to chat with me? 😸")
            

    def cadmus_chat():
        tutorial_text = """
Welcome to the chat!

This mode is centered around casual conversation and chatting about anything on your mind.
Ask me questions, tell me about your day, or if you get lost, ask me how you can progress.
I'll also chime in from time to time with thoughts of my own, think of me as your new bud!
"""
        if check_tutorial_complete("CadmusChat"):
            show_tutorial("CadmusChat", tutorial_text)
        else:
            offer_tutorial("CadmusChat", tutorial_text)
            cadmus.ascii_main()
            break_line()

        chatting = True

        while chatting is True:
            cadmus.ascii_main()
            print()
            break_line()
            print()

            chat = input("\nWhat's on your mind? ").strip("""\/<>,.?:;'[{]}`"!~@#$%^&*)(-_=+)|""").lower()

            if any (word in chat for word in cad_dolike):
                cadmus.update_rep(+5, "Cadmus appreciates your manners! 😊")
            elif any (word in chat for word in cad_nolike):
                cadmus.update_rep(-5, "Cadmus doesn't tolerate that tone...")

            elif any (word in chat for word in ["how are you doing", "how are you", "how you been", "whats up", "what up"]):
                print("🙀\nMy... I can't remember the last time someone asked me that. I'm doing absolutely amazing, thank you!")
                cadmus.update_rep(+10, "Cadmus loves your thoughtfullness!")
                pause_animation()
            
            elif any (word in chat for word in hellos):
                print(random.choice(hellos))
                pause_animation()

            elif any (word in chat for word in chat_patterns["inquiries"]["color_keywords"]):
                print("Well if we're talking colors, nothing beats a vibrant lime green!")
            elif any (word in chat for word in ["love you"]):
                print("😳"+"\n")

            elif any (word in chat for word in quit_check):
                chatting = False
                screen_clear()
                exit

            else:
                pause_animation()
                print("...")
                pause_animation()
                print("uhhh")