# PP Character Creator

import random
import time
import os
import json
import threading
from datetime import datetime
import getpass

#===================================================================================
#TOOL DICTIONARY/LIST DEFINITIONS
#===================================================================================
fullDict = {"Flame Sorcerer": 'The classic Fire Mage. The Flame Sorcerer makes use of fire magic to incinerate competition and achieve victory by any means necessary.',
               "Frost Sorcerer": "The ol' Frost Mage. This class utilizes ice and frost to freeze enemies and their ambitions.",
               "Storm Sorcerer": "Ah here's an interesting one. The storm mage harnesses the powers of thunder and lightning with shocking effects.",
               "Necromancer": "Here we have the defiler of death, the necromancer. This class makes use of what can no longer be used, the dead.",
               "Summoner": "With the power of friendship! This class takes advantage of good relationships and teamwork by summoning magical entities as your personal friend!",
               "Alchemancer": "Now this one is much more engaging than the rest. The alchemancer utilizes the very elements of existence to accomplish unimaginable feats.",
              #^mage
               "Berserker": "Guy go crazy",
               "Paladin": "Guy be Godly",
               "Grappler": "Guy be Wrastling",
               "Brawler": "Reckless and brutal, the Brawler brings the chaos to close-quarter rumbles. With a relentless fighting style and an unyielding spirit, the Brawler overwhelms opponents with sheer force and tenacity.",
               "Tank": "Guy be defending.",
               "Martial Artist": "This disciplined and esteemed fighter masters various combat techniques and philosophies, blending physical prowess with mental acuity to overcome any challenge.",
               "Boxer": "Calculated punches and precise jabs make the Boxer formidable in any fight. Focusing on technique and strategy, the Boxer can outmaneuver and outthink their adversaries and deliver knockout blows when they're least expected.",
              #^warrior
               "Arcane Trickster": "You Trick",
               "Assassin": "You Kill",
               "Shadow Dancer": "The Shadow Dancer is a master of stealth and deception, using the cover of darkness to outmaneuver and outwit their foes. With unparalleled agility, they strike from the shadows leaving enemies bewildered and defeated.",
               "Pirate": "You Sail",
               "Spiritwalker": "Using the power of the other side, you can communicate with spirits for benefit!",
               "Scout": "Boy Scout but Powerful",
               "Thief": "A.K.A. Mr. Steal your girl 🫦",
               "Rogue":"The classic dexterous menace. It'd be a shame if that coinpurse 'fell' off your belt.",
              #^rogue
               "Beast Master": "The Beast Master takes advantage of the mind of the beast. They form deep bonds with their animal companions, using their instincts and abilities to outwit and overwhelm foes in both combat and survival.",
               "Gunner": "Gunners use...guns... to shoot enemies from afar with precision and poise.",
               "Archer": "Big Bow",
               "Creature Tamer": "Big creature",
               "Feiry": "The magical woodland creatures",
              #^ranger
               }
allClasses = ["Paladin", "Sorcerer", "Gunner", "Brawler", "Berserker", "Archer", "Assassin", "Summoner", "Master", "Gunner", "Feiry", "Thief", "Scout"]

energyType = {
    "🔮 Divine":["Divine", "Holy", "Mystic",],
    "❤️‍🩹 Healing":["Restorative", "Mending", "Healing",], 
    "☀️ Light":["Luminous", "Bright", ""],
    #^blessed
    "👹 Hellish":["Demonic", "Hellish",],
    "🦠 Corruption":["Corrupted",], 
    "🌑 Dark":["Dark", "Shadowy",],
    #^cursed
    "⚗️ Chemical":["Acidic", "Toxic",], 
    "🔥 Flame":["Blazing", "Burning", "Flame"],
    "🌊 Water":["Drippy", "Surging", "Sopping",],
    "🪨 Earth":["Geological", "Rocky", ],
    "💨 Wind":["Breezy",],
    "⚡ Electric":["Electrifying", "Shocking", "Storm"], 
    "🌟 Plasma":["Shooting",], 
    "🧊 Frost":["Freezing", "Frosty", "Frost"],
    #^elemental
    "👟 Kinesis Shift":["Zoomy", "Speedy", "Quick"],
    "💪🏽 Strength Enhance":["Mighty",],
    "🧠 Intelligence Boost":["Thoughtful",],
    "⚖️ Mass Alignment":["Heavy", "Massive",],
    "🫨 Resonance":["Resonant"],
    #^physical
    "🕳️ Gravity":["Gravitatious",], 
    "🫗 Flow":["Rippling",],
    "⌛ Entropy":["Decaying",],
    "☢️ Radiation":["Radiant",],
    "✨ Arcane":["Arcane", "Enchanted", ],
    "✳️ Chaos":["Chaotic", "Unstable",],
    "❇️ Order":["Lawful", "Orderly"],
    #^primal
    "⛔ No Energy":[""],
}

allMorales = ['Good', 'Evil', 'Neutral']
allGenders = {
    "Male":{"Present":"he",
            "Refer":"him",
            "Possess":"his"
            }, 
    "Female":{"Present":"she",
            "Refer":"her",
            "Possess":"hers"
            },
    "Non-gendered":{"Present":"they",
            "Refer":"them",
            "Possess":"their"
            }
}

allRaces = {
    "Avian":["Bluejay", "Eagle", "Red-Tailed Hawk", ],
    "Humanoid":["Human", "Orc", "Elf",  "Giant", "Dwarf", "Cyber-Human", "Lizardkin", "Probiscis Monkey", "Gorilla", "Golden Snub-nosed Monkey",],          
    "Aquatic":["Anglerfish", "Sharkkin", "Crustacean", "Thalassian", "Octopus", "Squid", "Fish", "Mermaid", "Siren"],
    "Beast":["Bat", "Canine", "Feline", "Equid", "Buffalo", "Cow", "Pig", "Moose", "Troll", "Sheep", "Goat", "Tiger", "Lion", "Rat", "Mouse", "Rabbit", "Deer",],
    "Botanic":["Pumpkin", "Tree", "Kelp", "Rose Bush", "Shrub", "Cannabis Plant",],
    "Microscopic":["Ameba", "Virus", "Bacteria", "Tardigrade",],
    "Inanimate":["Boulder", "Book",],
    "Reptilian":["Alligator", "Crocodile", "Serpent", "Draconian",],
    "Insectoid":["Arachnid", "Centipede", "Millipede", "Butterfly", "Moth", "Beetle", "Bee",],
    "God-level":["Archangel", "Hellion", "Elemental", "Voiddwellers", "God"]   
            }

#===================================================================================
#UTILITY FUNCTIONS
#===================================================================================
userName = getpass.getuser().title()

def genNames(min_name=2, max_name=4):
    vowels = 'aeiou'
    cons = 'bcdfghjklmnpqrstvwxyz'
    name = ""

    for _ in range(random.randint(min_name, max_name)):
        c = random.choice(cons)
        v = random.choice(vowels)
        name += c + v

    return name.capitalize()

def saveCharacter(charName, charClass, charRace,  charGender, charMorale, charEnergy):
    saveDir = os.path.join(os.path.expanduser("~"), "PrimordialParables", "GeneratedCharacters")
    os.makedirs(saveDir, exist_ok=True)

    saveFile = os.path.join(saveDir, "characters.json")

    if os.path.exists(saveFile):
        with open(saveFile, "r", encoding="utf-8") as f:
            characters = json.load(f)
    else:
        characters = []

    newCharacter = {
        "Name": charName,
        "Class": charClass,
        "Race": charRace,
        "Gender": charGender,
        "Temperament": charMorale,
        "Energy": charEnergy,
        "Created at": datetime.now().isoformat()
    }
    characters.append(newCharacter)

    with open(saveFile, "w", encoding="utf-8") as f:
        json.dump(characters, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Character saved!\n\n(Total Characters: {len(characters)})")
    print(f"File Location: {saveFile}\n")

#===================================================================================
#CADMUS LOGIC (ANIMATIONS, DIALOGUE, REPUTATION, ETC.)
#===================================================================================

cadmusRep = 0
cadmusMood = "Neutral"

def repUpdate(points, reason=None):
    global cadmusRep, cadmusMood
    cadmusRep += points

    if cadmusRep <= -100:
        cadmusMood = 'Hateful'
    elif cadmusRep <= -50:
        cadmusMood = 'Spiteful'
    elif cadmusRep <= -25:
        cadmusMood = 'Angry'
    elif cadmusRep <= -10:
        cadmusMood = 'Grumpy'
    elif cadmusRep <= -5:
        cadmusMood = 'Annoyed'
    elif cadmusRep >= 10:
        cadmusMood = 'Pleased'
    elif cadmusRep >= 25:
        cadmusMood = 'Jovial'
    elif cadmusRep >= 50:
        cadmusMood = 'Delighted'
    elif cadmusRep >= 100:
        cadmusMood = 'Euphoric'
    else:
        cadmusMood = 'Neutral'
    if reason:
        print(f"\n[Cadmus seems {cadmusMood}] {reason}")

    
def cadmusGreetings():
    if cadmusMood == "Neutral":
        nLines = [
            "Hello welcome in, how can I help you?",
            f"Nice to see you stopped by {userName}.",
            "Thanks for stepping in, what's the goal today?",
            "Hello, what can I do for you?",
        ]
        print(random.choice(nLines))
        
        return {"luckMod": 0}
    
    elif cadmusMood == "Annoyed":
        ayLines = [
            "What do you need?",
            "There something you need?",
            "What can I do for you?",
        ]

        return {"luckMod": -0.1}
    
    elif cadmusMood == "Grumpy":
        gLines = [

        ]

        return {"luckMod": -0.5}

def cadSleep():
    os.system("cls")
    print("""
          
          |\      _,,,---,,_
    ZZZzz /,`.-'`'    -.  ;-;;,_
         |,4-  ) )-,_. ,\ (  `'-'
        '---''(_/--'  `-'\_)
          
        """)
    
    time.sleep(1.5)
    print("...")
    time.sleep(1.5)
    print("\nIs that a...")
    time.sleep(1.75)
    print("Cat?")
    time.sleep(2.5)

    print("\nPress ENTER to wake the cat...\n\n")

    stopAnim = threading.Event()

    def zAnim():
        z = "Z"
        while not stopAnim.is_set():
            print(f"\r{z}", end='', flush = True)
            z += "z"
            time.sleep(1.10)
    
    threadAnim = threading.Thread(target = zAnim)
    threadAnim.start()

    input()

    stopAnim.set()
    threadAnim.join()

    time.sleep(2.0)
    print("\nPlease...five more minutes...")
    time.sleep(2.0)
    print("...\n")
    time.sleep(2.0)
    os.system("cls")
    print("""
                  
            _                        
           \`*-.                    
            )  _`-.                 
           .  : `. .                
           : _   '  \               
  *meow*   ; *` _.   `*-._          
           `-.-'          `-.       
             ;       `       `.     
             :.       .        \    
             . \  .   :   .-'   .   
             '  `+.;  ;  '      :   
             :  '  |    ;       ;-. 
             ; '   : :`-:     _.`* ;
          .*' /  .*' ; .*`- +'  `*' 
          `*-*   `*-*  `*-*'
         
                  """
                  )

    print("\nAh hello new one, please forgive my little slumber." + "\nI am Cadmus, welcome to my humble Creation Corner!\n")
    time.sleep(1.75)
    

homeDir = os.path.expanduser("~")
fileMarker = os.path.join(homeDir, ".cgenFirstRun")

if not os.path.exists(fileMarker):
    with open(fileMarker, "w") as f:
        cadSleep()
        f.write("initialized")
else:
    os.system("cls")
    print(
        """
            _                        
           \`*-.                    
            )  _`-.                 
           .  : `. .                
           : _   '  \               
  *meow*   ; *` _.   `*-._          
           `-.-'          `-.       
             ;       `       `.     
             :.       .        \    
             . \  .   :   .-'   .   
             '  `+.;  ;  '      :   
             :  '  |    ;       ;-. 
             ; '   : :`-:     _.`* ;
          .*' /  .*' ; .*`- +'  `*' 
          `*-*   `*-*  `*-*'
                  """
    )
    print(cadmusGreetings())


#===================================================================================
#MAIN MENU AND SUBSEQUENTS
#===================================================================================

#def battleMode():

#def campaignMode():

def mainMenu(): 
    print("="*100)
    print("\n\n")
    print("Battle Arena | Campaign Mode | Character Creation | Check Relationship with Cadmus")
    print("\n\n")
    print("="*100)


mainMenu()


#===================================================================================
#CHARACTER CREATION LOGIC
#===================================================================================

def manual():
    while True:
        os.system("cls")
        print("Alright let's get started!\nFirst up, let's assign an energy type to your character for them to harness.")
        print("-"*100)
        charEnergy = random.choice(list(energyType.keys()))
        print("🪫  Energy Type: ", charEnergy)
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == 'y':
            break
        else:
            os.system("cls")

    while True:
        os.system("cls")
        charClass = input("Alright let's get started!\n\nWhat's your character's class? (Mage, Warrior, Rogue, etc.): ").title()
        print(charClass)
        if charClass in fullDict:
            print(f"Description: {fullDict[charClass]}")
            print("-"*100)
        redo = input("\nAre you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")
    
        
    while True:
        os.system("cls") 
        charRace = input("What's your character's species?\n\n(Human, Orc, Draconian, etc.): ").title()
        print("-"*100)
        redo = input("\nAre you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")

    while True:
        os.system("cls")
        charGender = input("What's your character's gender: ").title()
        print("-"*100)
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")

    while True:
        os.system("cls") 
        charMorale = input("Okay what's this character's morality?\n\nAre they good, evil, or more neutral: ")
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")

    while True:
        os.system("cls") 
        charTrait = input("Every character has a unique trait that defines them. What's theirs: ")
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")

    while True:
        charName = input("Now finally, what's their name: ")
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")

    print("-"*100)
    print("Alright, we're done, another character down!\n\nHere's the character you created:")
    time.sleep(2.0)
    os.system("cls")
    print("Generating...")
    time.sleep(3.0)
    os.system("cls")
    time.sleep(1.25)
    print("...")
    time.sleep(2.0)
    os.system("cls")
    print("="*100)

    print("Name: ", charName) 
    print("-"*75)      
    print(
        "\nEnergy: ", charEnergy,
        "\nClass: ", charClass,
        "\nSpecies: ", charRace,
        "\nGender: ", charGender,
        "\nTemperament: \n", charMorale
    )      
    
    print("="*100)
    save = input("Would you like to save your character? ")
    
def auto():
    os.system("cls")
    print("Generating Prompts...")
    time.sleep(1.25)

    while True:
        os.system("cls")
        print("First up, let's assign an energy type to your character for them to harness.")
        print("-"*100)
        charEnergy = random.choice(list(energyType.keys()))
        print("🪫  Energy Type: ", charEnergy)
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == '':
            break
        else:
            os.system("cls")

    while True:
        os.system("cls")
        print("Now let's get a gender for how your character identifies.")
        print("-"*100)
        charGender = random.choice(list(allGenders.keys()))
        print(f"💨 Gender: {charGender}\n")
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        pronouns = allGenders[charGender]
        if redo == '':
            break
        else:
            os.system("cls")    

        
    while True:
        os.system("cls")
        print("Here we'll generate your character's species. This is my favorite part!")
        print("-"*100)
        keyRace = random.choice(list(allRaces.keys()))
        charRace = random.choice(allRaces[keyRace])
        print(f"😶 Species: {charRace}\n")
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == '':
            break
        else:
            os.system("cls")

    while True:
        os.system("cls")
        print("This is where we determine how your character makes decisions.")
        print("-"*100)
        charMorale = random.choice(allMorales)
        print(f"🎓 Temperament: {charMorale}\n")
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == '':
            break
        else:
            os.system("cls")

    while True:
        os.system("cls")
        print("Here's a random name for your character.")
        print("-"*100)
        charName = genNames()
        print(f"📝 : {charName}\n")
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == '':
            break
        else:
            os.system("cls")

    loreTemps = [
    f"One moment in the {charEnergy} was all it took to completely shift their mind into it.",
    f"Some creatures can't be described. They just are. Molded by the {charEnergy}.",
    f"Time long passed, they don't even remember their origin. Only the aftermath of the {charEnergy}.",
    f"How could {pronouns['Present']} be forgotten. The {charEnergy} sealed {pronouns['Refer']} fate long ago.",
    f"Through sheer will and chaos, {charEnergy} birthed the only being worthy of weilding it... {charName}",
    f"Cosmic entites swirl in a never-ending dance of {charEnergy}, causing meteors to fall, making way for {charName}, our One True Hero.",
]

    while True:
        os.system("cls")
        print("Final step alert!! Let's get a class for your character, this'll determine the abilites they have.")
        print("-"*100)
        charTrait = random.choice(energyType[charEnergy])
        tempClass = random.choice(allClasses)
        charClass = f"{charTrait} {tempClass}"
        charLore = random.choice(loreTemps)
        print(f"🏛️  Character Class: {charClass}")
        if charClass in fullDict:
            print(f"🗒️  Description: {fullDict[charClass]}\n")
        else:
            print(f"🗒️  Description: {charLore}\n")
        redo = input("Are you happy with this selection? (ENTER to Continue/Type anything to redo) -> ")
        if redo == '':
            break
        else:
            os.system("cls")
    
    redo = ("\nYou happy with your creation or would you like to start over? (ENTER to Continue/Type anything to redo) -> ")
    if redo == '':
        auto()
    else:
        pass

    print("-"*25)
    print("Alright, we're done!\nHere's the character you created:")
    print("-"*25)
    print("Generating...")
    time.sleep(1.25)
    print("...")
    time.sleep(2.0)
    print("...\n")
    print("="*25)
    print("Name:\t", charName,"\n", 
          "-"*25,
          "\nEnergy:\t", charEnergy,
          "\nClass:\t", charClass,
          "\nRace:\t", charRace,
          "\nGender:\t", charGender,
          "\nMorale:\t", charMorale)

    print("="*25)

    save = input("Would you like to save your character?")

    

def creation():
    
    qry = input("You know what kind of character you want to make? ")

    if any (word in qry.lower() for word in ["please", "thank you", ]):
        repUpdate(+5, "Cadmus appreciates your manners! 😊")
    if any (word in qry.lower() for word in ["idiot", "shut up", "stupid"]):
        repUpdate(-5, "Cadmus's pupils slit...")

    if qry.lower().strip("?.,';:/[]") == "how are you doing":
            print("\n🙀\nMy... I can't remember the last time someone asked me that. I'm doing absolutely marvelous, thank you!")
    elif qry.lower().strip("?.,';:/[]") == "who made you":
        print("My parents :D")
    elif qry.lower().strip("?.,';:/[]") == "whats your favorite color":
        print("Ooooh that's a tough one! I think I'd have to go with a nice vibrant... lime green. Yes, that's a mezmerizing color.")
    elif qry.lower().strip("?.,';:/[]") == "whats that" or qry.lower().strip("?.,';:/[]") == "what is that":
        print("That's my pet goldfish Sir Bubblesire III. He's a great listener.")
    elif qry.lower().strip('.').strip(" ").strip("es") == 'y':
        manual()
    elif qry.lower().strip(".").strip(" ").strip('ope') == 'n':
        print("That's alright! I'll help you get started with a random character:")
        time.sleep(1.0)
        auto()
    else:
        qry = False
        print("I apologize I must've misexplained something. Let's try this again.")
        while qry == False:
            qry =input('Do you have an established idea for who your character may be? (Please Answer: Yes or No) -> ')
            if qry.lower().strip(".").strip(" ").strip("es") == 'y':
                qry = True
                manual()
            elif qry.lower().strip(".").strip(" ").strip("ope") == 'n':
                auto()
            else:
                qry = False
    
    again = input("Would you like to create another character? ")
    if again.lower().strip('.').strip("es").strip(" ") == 'y':
        creation()
    else:
        print("Thanks for stopping by!")

creation()


