# PP Character Creator

import random
import time
import os
import json
import threading
from datetime import datetime
import getpass
import sys

RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
RESET = '\033[0m'
BOLD = '\033[1m'
DIM = '\033[2m'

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
allClasses = [
    "Paladin", "Brawler", "Berserker", "Warrior", "Boxer", "Martial Artist", "Grappler", "Tank",
    #^warrior
    "Assassin",  "Master", "Pirate", "Feiry", "Thief", "Scout", "Tamer", "Rogue", "Trickster",
    #^rogue
    "Archer", "Gunner",
    #^ranger
    "Sorcerer", "Alchemancer", "Necromancer", "Summoner",
    #^mage
              ]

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
    "🔥 Flame":["Blazing", "Burning", "Flame", "Flaming",],
    "🌊 Water":["Drippy", "Surging", "Sopping", "Water", ],
    "🪨 Earth":["Geological", "Rocky", "Earth"],
    "💨 Wind":["Breezy", "Wind", "Airy", ],
    "⚡ Electric":["Electrifying", "Shocking", "Storm", "Electric"], 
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
    "✨ Pure":["Arcane", "Enchanted", "Pure", ],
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
    "Inanimate":["Boulder", "Book", "Playstation 2", "Bottle"],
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

def loadCharacters():
    saveDir = os.path.join(os.path.expanduser("~"), "PrimordialParables", "GeneratedCharacters")
    saveFile = os.path.join(saveDir, "characters.json")
    
    if not os.path.exists(saveFile):
        print("\n📭 No characters found! You haven't created any yet.\n")
        return None
    
    try:
        with open(saveFile, "r", encoding="utf-8") as f:
            characters = json.load(f)
        
        if not characters:
            print("\n📭 No characters found!\n")
            return None
        
        print(f"\n{'='*100}")
        print(f"📚 Your Saved Characters ({len(characters)} total)")
        print(f"{'='*100}\n")
        
        for i, char in enumerate(characters, 1):
            print(f"{i}. {char['Name']}")
            print(f"   Class: {char['Class']}")
            print(f"   Race: {char['Race']}")
            print(f"   Gender: {char['Gender']}")
            print(f"   Temperament: {char['Temperament']}")
            print(f"   Energy: {char['Energy']}")
            print(f"   Created: {char['Created at']}")
            print(f"{'-'*100}\n")
        
        return characters
        
    except Exception as e:
        print(f"\n❌ Error loading characters: {e}\n")
        return None

def typewriter(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


#===================================================================================
#CADMUS LOGIC (ANIMATIONS, DIALOGUE, REPUTATION, ETC.)
#===================================================================================

def loadCadmusRep():
    
    saveDir = os.path.join(os.path.expanduser("~"), "PrimordialParables")
    repFile = os.path.join(saveDir, "cadmusReputation.json")
    
    if os.path.exists(repFile):
        try:
            with open(repFile, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data.get("reputation", 0)
        except:
            return 0
    return 0

def saveCadmusRep(reputation):
    
    saveDir = os.path.join(os.path.expanduser("~"), "PrimordialParables")
    os.makedirs(saveDir, exist_ok=True)
    
    repFile = os.path.join(saveDir, "cadmusReputation.json")
    
    data = {
        "reputation": reputation,
        "last_updated": datetime.now().isoformat()
    }
    
    with open(repFile, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def repUpdate(points, reason=None):
    global cadmusRep, cadmusMood
    cadmusRep += points

    if cadmusRep <= -500:
        cadmusMood = 'Hateful'
    elif cadmusRep <= -100:
        cadmusMood = 'Angry'
    elif cadmusRep <= -50:
        cadmusMood = 'Spiteful'
    elif cadmusRep <= -25:
        cadmusMood = 'Grumpy'
    elif cadmusRep <= -10:
        cadmusMood = 'Annoyed'
    elif cadmusRep >= 10:
        cadmusMood = 'Pleased'
    elif cadmusRep >= 25:
        cadmusMood = 'Jovial'
    elif cadmusRep >= 50:
        cadmusMood = 'Delighted'
    elif cadmusRep >= 100:
        cadmusMood = 'Euphoric'
    elif cadmusRep >= 500:
        cadmusMood = 'Starstruck'
    else:
        cadmusMood = 'Neutral'

    saveCadmusRep(cadmusRep)

    if reason:
        print(f"\n[Cadmus seems {cadmusMood}] {reason}")

cadmusRep = loadCadmusRep()
cadmusMood = "Neutral"

if cadmusRep <= -500:
        cadmusMood = 'Hateful'
elif cadmusRep <= -100:
        cadmusMood = 'Angry'
elif cadmusRep <= -50:
        cadmusMood = 'Spiteful'
elif cadmusRep <= -25:
        cadmusMood = 'Grumpy'
elif cadmusRep <= -10:
        cadmusMood = 'Annoyed'
elif cadmusRep >= 10:
        cadmusMood = 'Pleased'
elif cadmusRep >= 25:
        cadmusMood = 'Jovial'
elif cadmusRep >= 50:
        cadmusMood = 'Delighted'
elif cadmusRep >= 100:
        cadmusMood = 'Euphoric'
elif cadmusRep >= 500:
        cadmusMood = 'Starstruck'
else:
    cadmusMood = "Neutral"
    
def cadmusGreetings():
    if cadmusMood == "Neutral":
        nLines = [
            "Hello welcome in, how can I help you?",
            f"Nice to see you stopped by {userName.title()}.",
            "Thanks for stepping in, what's the goal today?",
            "What can I do for you?",
        ]
        return(random.choice(nLines))
    
    elif cadmusMood == "Annoyed":
        ayLines = [
            "What do you need?",
            "There something you need?",
            "Oh great, you're here. My day was going too well anyway.",
        ]
        return(random.choice(ayLines))

    
    elif cadmusMood == "Grumpy":
        gLines = [
            "Ugh, you're here again."

        ]
        return(random.choice(gLines))
    
    elif cadmusMood == "Spiteful":
        spLines = [
            "Funny seeing you here on trash day. I thought sanitation would've picked you up."

        ]
        return(random.choice(spLines))
    
    elif cadmusMood == "Angry":
        anLines = [
            "You're lucky I let you in here.",

        ]
        return(random.choice(anLines))
    
    elif cadmusMood == "Hateful":
        htLines = [
            "[Cadmus hisses]",

        ]
        return(random.choice(htLines))

    elif cadmusMood == "Pleased":
        pLines = [
            f"Ah hello {userName}, good to see you!",

        ]
        return(random.choice(pLines))

    elif cadmusMood == "Jovial":
        jLines = [
            "Finally someone worthwhile walks in.",

        ]
        return(random.choice(jLines))

    elif cadmusMood == "Happy":
        hyLines = [
            "It's always a pleasure to see a friendly face.",

        ]
        return(random.choice(hyLines))

    elif cadmusMood == "Delighted":
        dLines = [
            "Thank goodness it's you! I thought the IRS was here again..."

        ]
        return(random.choice(dLines))

    elif cadmusMood == "Euphoric":
        eLines = [
            "My favorite person it's wonderful to see you!",
        ]
        return(random.choice(eLines))
    
    elif cadmusMood == "Starstruck":
        ssLines = [
            "[Cadmus purrs and runs over to you]"
        ]
        return(random.choice(ssLines))
    


def cadmusASCII():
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

def cadmusCASCII():
    print("""
                                                               |
                                                               |
                                                            .-----.
                                                          ,' __/|_ `.
                                                         ,    {~)    :
                                        /:\              :   //~_)  _:__
                            __,---.__ /::::\             : ~~~/' \~~====
                           `-.__     \:::::/              :   ~;;~  .'
                             ;;:\--.__`--.--._             `._____.'
                           ,;;'` `    `--.__  `-._
                           `,  ,\       /,  `--.__;
                           <   (o) ___ (o)   >
                          <        \:/        >
                           <     ._,"._,     >
                   _.---._  `-.    ~~~    .-'
                 .'._.--. `.   `~:~~~~~~:'
                 `-'     `. `.  :        :
                          :__: :________  :___
                      ;'xx:XXxxxxxxxxxx:xxxXXX:xx:
                    :::xx:XXXX:xxxxxxxxx:XXXXXX:xxx:.
                   ::xxx:XXX/X;xxxxxxxxxx:XXXXXX:xxx:.
           |||    ::xxx:XXX// xxxxxxxxxx// XXXXXX:xxx:.         []
         ||||||  ||xxxx:XX//   xxxxxxxx//   XXXXXX:xx||     .:||:|:||.
    ___    |||   ||xxx:XX//  0  xxxxxx// 0   XXXXX:xx||    .:||^:|:^||.
  ,'   `.. |||   `::xx:XXXXX:xxxx/ \\xxxxx:XXXXXXXX:xx:'    ::|:::V:::|:
  |     || |||    `::xx:XXXXX:xxx___Xxxx:XXXXXXXX:xx:'     `::|UUUUU:|'
  |R.I.P|| |||     `::xx:XXXXXxxxxxxxxxxxXXXXXXX:x::'       `::|::::|'
  |     ||'''''      `:xx:XX \/  \/  \/ \/XXXXX:xx:'       ''''''''''''
 '''''''''             `.x:XXXXxxxxxxxxxxXXXXxx;''
''''''''''''''''''''''   ~~~~~~~~~~~~~~~~~~~~~~   ''''''''''''''''''''''''

    """)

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

    print("\nPress Press ENTER to wake the cat...\n\n")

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

    cadmusASCII()
    typewriter("\nAh hello new one, please forgive my little slumber..." + "\nI am Cadmus, welcome to my humble Creation Corner!\n")
    time.sleep(1.50)

#===================================================================================
#CHARACTER CREATION LOGIC
#===================================================================================

def manual():
    while True:
        os.system("cls")
        print("Alright let's get started!\n\nFirst up, let's assign an energy type to your character for them to harness.")
        print("-"*100)
        charEnergy = random.choice(list(energyType.keys()))
        print("🪫  Energy Type: ", charEnergy)
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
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
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")
    
        
    while True:
        os.system("cls") 
        charRace = input("What's your character's species?\n\n(Human, Orc, Draconian, etc.): ").title()
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")

    while True:
        os.system("cls")
        charGender = input("What's your character's gender: ").title()
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")

    while True:
        os.system("cls") 
        charMorale = input("Okay what's this character's morality?\n\nAre they good, evil, or more neutral: ")
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")

    while True:
        os.system("cls") 
        charTrait = input("Every character has a unique trait that defines them. What's theirs: ")
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            os.system("cls")

    while True:
        charName = input("Now finally, what's their name: ")
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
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
    print("-"*100)      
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
    print("That's alright! I'll help you get started with a random character.\n\n" + "-"*100)
    time.sleep(1.0)
    print("\nGenerating Prompts...")
    time.sleep(1.25)

    while True:
        os.system("cls")
        print("First up, let's assign an energy type to your character for them to harness.\n")
        print("-"*100)
        charEnergy = random.choice(list(energyType.keys()))
        print("\n🪫  Energy Type: ", charEnergy)
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == '':
            break
        else:
            os.system("cls")

    while True:
        os.system("cls")
        print("Now let's get a gender for how your character identifies.\n")
        print("-"*100)
        charGender = random.choice(list(allGenders.keys()))
        print(f"\n💨 Gender: {charGender}\n")
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        pronouns = allGenders[charGender]
        if redo == '':
            break
        else:
            os.system("cls")    

        
    while True:
        os.system("cls")
        print("Here we'll generate your character's species. This is my favorite part!\n")
        print("-"*100)
        keyRace = random.choice(list(allRaces.keys()))
        charRace = random.choice(allRaces[keyRace])
        print(f"\n😶 Species: {charRace}\n")
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == '':
            break
        else:
            os.system("cls")

    while True:
        os.system("cls")
        print("This is where we determine how your character makes decisions.\n")
        print("-"*100)
        charMorale = random.choice(allMorales)
        print(f"\n🎓 Temperament: {charMorale}\n")
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == '':
            break
        else:
            os.system("cls")

    while True:
        os.system("cls")
        print("Here's a random name for your character.\n")
        print("-"*100)
        charName = genNames()
        print(f"\n📝 : {charName}\n")
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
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
        print("Final step alert!! Let's get a class for your character, this'll determine the abilites they have.\n")
        print("-"*100)
        charTrait = random.choice(energyType[charEnergy])
        tempClass = random.choice(allClasses)
        charClass = f"{charTrait} {tempClass}"
        charLore = random.choice(loreTemps)
        print(f"\n🏛️  Character Class: {charClass}")
        if charClass in fullDict:
            print(f"🗒️  Description: {fullDict[charClass]}\n")
        else:
            print(f"🗒️  Description: {charLore}\n")
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == '':
            break
        else:
            os.system("cls")

    os.system("cls")
    redo = input("\nAre you going to keep your creation or would you like to start over? \n(Press ENTER to Keep/Type ANYTHING to redo the whole character) -> ")
    if redo == '':
        pass
    else:
        auto()

    os.system("cls")
    print("Alright, we're done!\nHere's the character you created:")
    print("-"*25)
    print("Generating...")
    time.sleep(2.0)
    os.system("cls")
    print("...")
    time.sleep(1.25)
    print("...\n")
    os.system("cls")
    print("Name:\t", charName,"\n" + "-"*25,
          "\nEnergy:\t", charEnergy,
          "\nClass:\t", charClass,
          "\nRace:\t", charRace,
          "\nGender:\t", charGender,
          "\nMorale:\t", charMorale)

    print("="*25)

    save = input("\nWould you like to save your character? ")
    if any (word in save.lower() for word in ["yes", "y", "ye", "yuh"]):
        saveCharacter(charName, charClass, charRace,  charGender, charMorale, charEnergy)
    else:
        pass

def creation():
    typewriter("Ahhh so you've chosen character creation. A fine choice, this is my bread and butter.\n\n")

    creating = True

    print("-"*100)

    while creating is True:
        qry = input("\n\nDo you know what kind of character you'd like to make? ")

        if any (word in qry.lower() for word in ["please", "thank you", "thanks"]):
            repUpdate(+5, "Cadmus appreciates your manners! 😊")
        if any (word in qry.lower() for word in ["idiot", "shut up", "stupid", "bitch",]):
            repUpdate(-5, "Cadmus doesn't tolerate that tone...")
        
        if any (word in qry.lower() for word in ["yes", "y", "ye", "yuh"]):
            manual()
        elif any (word in qry.lower().strip("'") for word in ["no", "n", "nope", "dont know", "do not know", "dont really know",]):
            auto()
        else:
            qry = False
            print("I apologize I must've misexplained something. Let's try this again.")
            
            while qry == False:
                qry =input('Do you have an established idea for who your character may be? (Please Answer: Yes or No) -> ')
                if any (word in qry.lower() for word in ["yes", "y", "ye", "yuh"]):
                    qry = True
                    manual()
                elif any (word in qry.lower() for word in ["no", "n", "nah",]):
                    auto()
                else:
                    qry = False
        
        again = input("Would you like to create another character? ")
        if any (word in again.lower() for word in ["yes", "y", "ye", "yuh"]):
            creation()
        else:
            print("Thanks for stopping by!")
            time.sleep(1.50)
            mainMenu()

#===================================================================================
#MAIN MENU AND SUBSEQUENT MODES
#===================================================================================

def cadCorner():
    os.system("cls")
    typewriter("""
           .      ..
   __..---/______//-----.        ((  )
 .".--.```|    - /.--.  =:    ( VROOM! ))  
(.: {} :__L______: {} :__; __--( __- -_= ) 
   *--*           *--*                     
    """)
    time.sleep(1.0)
    typewriter("✅ Traveling to Cadmus's Corner...")
    time.sleep(1.20)

    os.system("cls")
    print("""

                   %\\            %\\
                  %% \\          %% \\           
                 %%   \\        %%   \\         
                %%%    \\      %%%    \\       
               %%%      \\    %%%      \\   
              %%%%       \\  %%%%       \\   
             %%%%         \\%%%%         \\ 
            %%%%%         %%%%%          \\
           %%%%%       .-%%%%%,---------------.           
                     .'.'     |   Welcome to  |           
                  .-' /       |  Cad's Corner |
              _.-'   :        `-------++------'
         .--'"       `.               ||
       ,'              `-._           ||       
      :                    `--..._____||_________
      :           
      `.           

    """)
    time.sleep(1.5)
    typewriter("✅ Traveling to Cadmus's Corner...")
    time.sleep(1.0)
    os.system("cls")
    print("""
      ______
   ,-' ;  ! `-.
  / :  !  :  . \\
 |_ ;   __:  ;  |
 )| .  :)(.  !  |
 |"    (##)  _  |
 |  :  ;`'  (_) (
 |  : cadmus :  |
 )_ !  ,  ;  ;  |
 || .  .  :  :  |
 |" .  |  :  .  |
 | ____;----.___|

    """)
    time.sleep(1.5)
    os.system("cls")
    print("""
     ______
   ,-' ;  ! `-.
  / :  !  :  . \\
 |_ ;   __:  ;  |\\
 )| .  :)(.  !  | \\
 |"    (##)  _  |  \\
 |  :  ;`'  (_) (   \\
 |  : cadmus :  |    \\
 )_ !  ,  ;  ;  |     \\
 || .  .  :  :  |      \\
 |" .  |  :  .  |       \\
 | ____;----.___|        \\

    """)
    time.sleep(2.5)
    os.system("cls")
    print("Welcome in!")
    print("""
                                    ,
              ,-.       _,---._ __  / \\
             /  )    .-'       `./ /   \\
            (  (   ,'            `/    /|
             \  `-"             \\'\   / |
              `.              ,  \ \ /  |
               /`.          ,'-`----Y   |
              (            ;        |   '
              |  ,-.    ,-'         |  /
              |  | (   |            | /
              )  |  \  `.___________|/
              `--'   `--'

          """)
    time.sleep(1.0)
    typewriter("Gimme just a second...")
    time.sleep(2.0)
    os.system("cls")
    cadmusCASCII()
    print("\n" + "-"*125)
    

def campaignMode():
    typewriter("✅ Campaign Mode Selected")

def chatWcadmus():
    cadmusASCII()
    print("-"*100)
    typewriter("\nOh you want to chat with me? 😸")

    chatting = True

    while chatting:
        chat = input("\nWhat's on your mind? ")
        if any (word in chat.lower() for word in ["please", "thank you", "thanks"]):
            repUpdate(+5, "Cadmus appreciates your manners! 😊")
        if any (word in chat.lower() for word in ["idiot", "shut up", "stupid", "bitch",]):
            repUpdate(-5, "Cadmus doesn't tolerate that tone...")

        if any (word in chat.lower() for word in ["how are you doing", "how are you", "how you been", "whats up", "what up"]):
                print("🙀\nMy... I can't remember the last time someone asked me that. I'm doing absolutely amazing, thank you!")
                repUpdate(+10, "[Cadmus loves your thoughtfullness!]")
                howYou = input("How are you? ")
                if any (word in howYou.lower() for word in ["bad", "terrible", "not good", "ass", "shitty", "shit", "horrible",]):
                    print("😢 I'm sorry gangimus prime I hate that for you.")
                    repUpdate(+2, "[Cadmus appreciates your honesty!]")
                if any (word in howYou.lower() for word in ["good", "decent", "amazing", "great", "fantastic", "phenomenal", "stupendous"]):
                    print("I love that for you!")
                else:
                    print("uhhh")

        if any (word in chat.lower() for word in ["hello"]):
            print(cadmusGreetings())
        if any (word in chat.lower() for word in ["whats your favorite color", "you got a favorite color", "is there a color you like", "you like any colors"]):
            print("Ooooh that's a tough one! I think I'd have to go with a nice vibrant... lime green. Yes, that's a mezmerizing color.")
        if any (word in chat.lower() for word in ["love you"]):
            print("😳"+"\n")

        if any (word in chat.lower() for word in ["bye", "goodbye", "see ya", "see you", "peace out"]):
            chatting = False
            os.system("cls")



def partyStatus():
    typewriter("✅ Here's your currenty party: " + "\n" + "-"*100)

    characters = loadCharacters()
    
    if characters:
        choice = input("\nWould you like to (V)iew details, (D)elete a character, or (B)ack to menu? ")
        if any(word in choice.lower() for word in ["v", "view", "details"]):
            charNum = input("Enter character number: ")
            try:
                idx = int(charNum) - 1
                if 0 <= idx < len(characters):
                    char = characters[idx]
                    print(f"\n{'='*100}")
                    print(f"📋 {char['Name']} - Full Details")
                    print(f"{'='*100}")
                    for key, value in char.items():
                        print(f"{key}: {value}")
                    print(f"{'='*100}\n")
                else:
                    print("Invalid character number!")
            except ValueError:
                print("Please enter a valid number!")

def mainMenu():
    menu = True

    while menu is True:
        print("") 
        print("="*100)
        print("\n\n")
        print("Cadmus's Corner | Campaign Mode | Character Creation | Chat with Cadmus | Party Status")
        print("\n\n")
        print("="*100)
        print("\n")
        mode = input("Select a Mode to Play: ")
        if any (word in mode.lower() for word in ["cadmus corner", "cadmus's corner", "corner", "cad corner", "cadcorner", "cadmuscorner"]):
            os.system("cls")
            cadCorner()
        elif any (word in mode.lower() for word in ["character", "character creation", "creation", "create"]):
            os.system("cls")
            creation()
        elif any (word in mode.lower() for word in ["campaign", "campaign mode", "story"]):
            os.system("cls")
            campaignMode()
        elif any (word in mode.lower() for word in ["chat", "cadmus", "chat with cadmus"]):
            os.system("cls")
            chatWcadmus()
        elif any (word in mode.lower() for word in ["party", "party status", "created characters", "status"]):
            os.system("cls")
            partyStatus()
        elif any (word in mode.lower() for word in ["exit", "quit", "leave", "end"]):
            menu = False
            exit
        else:
            os.system("cls")
            cadmusASCII()
            print("-"*100 + "\n")
            print(cadmusGreetings())
            

def achievements():
    print("xxx")

def hiddenInteraction():
    print("xxx")

#==========================================================
# ACTUAL PORTION TO MAKE ALL THIS RUN
#==========================================================

homeDir = os.path.expanduser("~")
fileMarker = os.path.join(homeDir, ".cgenFirstRun")

if not os.path.exists(fileMarker):
    with open(fileMarker, "w") as f:
        cadSleep()
        f.write("initialized")
else:
    os.system("cls")
    cadmusASCII()
    print("-"*100)
    typewriter("\n"+cadmusGreetings())
    mainMenu()