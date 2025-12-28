# PP Character Creator

import random
import time
import os
import json
import threading
from datetime import datetime
import getpass
import sys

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
all_classes = [
    "Paladin", "Brawler", "Berserker", "Warrior", "Boxer", "Martial Artist", "Grappler", "Tank",
    #^warrior
    "Assassin",  "Master", "Pirate", "Feiry", "Thief", "Scout", "Tamer", "Rogue", "Trickster",
    #^rogue
    "Archer", "Gunner", "Slinger", "Yo-Yo Enthusiast"
    #^ranger
    "Sorcerer", "Alchemancer", "Necromancer", "Summoner",
    #^mage
              ]

energy_types = {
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

all_morales = ['Good', 'Evil', 'Neutral']
all_genders = {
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

all_races = {
    "Avian":["Bluejay", "Bald Eagle", "Red-Tailed Hawk", "Hummingbird"],
    "Thinkers":["Human", "Elf", "Cyber-Human", "Orc", "Giant", "Dwarf", "Lizardkin", "Draconian",],
    "Beast":["Bat", "Canine", "Feline", "Equid", "Buffalo", "Cow", "Pig", "Moose", "Sheep", "Goat", "Tiger", "Lion", "Rat", "Mouse", "Rabbit", "Deer",],
            }

unlockable_races = {
    "God-level":["Archangel", "Hellion", "Elemental", "Voiddwellers", "God"],
    "Insectoid":["Arachnid", "Centipede", "Millipede", "Butterfly", "Moth", "Beetle", "Bee",],
    "Botanic":["Pumpkin", "Tree", "Kelp", "Rose Bush", "Shrub", "Cannabis Plant",],
    "Microscopic":["Ameba", "Virus", "Bacteria", "Tardigrade",],
    "Inanimate":["Boulder", "Book", "Playstation 2", "Bottle", "Juicebox"],
    "Reptilian":["Alligator", "Crocodile", "Serpent", ],
    "Humanoid":["Probiscis Monkey", "Gorilla", "Golden Snub-nosed Monkey", "Troll",],          
    "Aquatic":["Anglerfish", "Sharkkin", "Crustacean", "Thalassian", "Octopus", "Squid", "Fish", "Mermaid", "Siren", "Shark"],
}

#===================================================================================
#UTILITY FUNCTIONS
#===================================================================================

def screen_clear():
    os.system("cls" if os.name == "nt" else "clear")

user_name = getpass.getuser().title()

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
    save_dir = os.path.join(os.path.expanduser("~"), "PrimordialParables", "GeneratedCharacters")
    os.makedirs(save_dir, exist_ok=True)

    saveFile = os.path.join(save_dir, "characters.json")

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
    save_dir = os.path.join(os.path.expanduser("~"), "PrimordialParables", "GeneratedCharacters")
    saveFile = os.path.join(save_dir, "characters.json")
    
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

def typewriter(text, delay=0.02):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def confirm():
    choice = input("")
    


def border():
    print("="*200)

def break_line():
    print("-"*200)

def pause_animation():
    time.sleep(2.0)

#===================================================================================
# TUTORIAL SYSTEM
#===================================================================================

def check_tutorial_complete(mode_name):
    save_dir = os.path.join(os.path.expanduser("~"), "PrimordialParables", "tutorials")
    os.makedirs(save_dir, exist_ok=True)
    
    marker_file = os.path.join(save_dir, f"{mode_name}_complete.json")

    return not os.path.exists(marker_file)

def mark_tutorial_complete(mode_name):
    save_dir = os.path.join(os.path.expanduser("~"), "PrimordialParables", "tutorials")
    os.makedirs(save_dir, exist_ok=True)
    
    marker_file = os.path.join(save_dir, f"{mode_name}_complete.json")
    completion_date = f"Tutorial completed: {datetime.now().isoformat()}"

    with open(marker_file, "w", encoding="utf-8") as f:
        json.dump(completion_date, f, indent=2)

def show_tutorial(mode_name, tutorial_text):
    screen_clear()
    typewriter(f"📚 {mode_name.title()} - T U T O R I A L")
    border()
    print()
    typewriter(tutorial_text)
    print()
    border()
    input("\nPress ENTER to Continue...")
    mark_tutorial_complete(mode_name)

def offer_tutorial(mode_name, tutorial_text):
    print("\n💡 Press 'T' for Tutorial")

    choice = input("-> ").lower()

    if choice == "t":
        show_tutorial(mode_name, tutorial_text)
        return True
    else:
        return False



#===================================================================================
#CADMUS LOGIC (ANIMATIONS, DIALOGUE, REPUTATION, ETC.)
#===================================================================================

class Cadmus:
    def __init__(self):
        self.reputation = self.load_rep
        self.mood = "Neutral"

    def load_rep(self):
        
        save_dir = os.path.join(os.path.expanduser("~"), "PrimordialParables")
        rep_file = os.path.join(save_dir, "cadmusReputation.json")
        
        if os.path.exists(rep_file):
            try:
                with open(rep_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return data.get("reputation", 0)
            except:
                return 0
        return 0
    
    def save_rep(self):
        
        save_dir = os.path.join(os.path.expanduser("~"), "PrimordialParables")
        os.makedirs(save_dir, exist_ok=True)
        
        rep_file = os.path.join(save_dir, "cadmusReputation.json")
        
        data = {
            "reputation": self.reputation,
            "last_updated": datetime.now().isoformat()
        }
        
        with open(rep_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    
    def calc_mood(self, reputation):
        if reputation <= -500:
                return 'Hateful'
        elif reputation <= -100:
                return 'Angry'
        elif reputation <= -50:
                return 'Spiteful'
        elif reputation <= -25:
                return 'Grumpy'
        elif reputation <= -10:
                return 'Annoyed'
        elif reputation >= 500:
                return 'Starstruck'
        elif reputation >= 100:
                return 'Euphoric'
        elif reputation >= 50:
                return 'Delighted'
        elif reputation >= 25:
                return 'Jovial'
        elif reputation >= 10:
                return 'Pleased'
        else:
            return "Neutral"
        
    def update_rep(self, points, reason=None):
        self.reputation += points
        self.mood = self.calc_mood(self.reputation)
        self.save_rep()

        if reason:
            print(f"\n[Cadmus seems {self.mood}] {reason}")

    def cad_greetings(self):
        all_greetings = {
            "Neutral": [
                "Hello welcome in, how can I help you?",
                f"Nice to see you stopped by {user_name.title()}.",
                "Thanks for stepping in, what's the goal today?",
                "What can I do for you?",
                ""
            ],
        
            "Annoyed":[
                "What do you need?",
                "There something you need?",
                "Oh great, you're here. My day was going too well anyway.",
            ],
        
            "Grumpy":[
                "Ugh, you're here again."

            ],

            "Spiteful":[
                "Funny seeing you here on trash day. I thought sanitation would've picked you up."

            ],
        
            "Angry":[
                "You're lucky I let you in here.",

            ],
        
            "Hateful":[
                "[Cadmus hisses]",

            ],

            "Pleased":[
                f"Ah hello {user_name}, good to see you!",

            ],

            "Jovial":[
                "Finally someone worthwhile walks in.",

            ],

            "Happy":[
                "It's always a pleasure to see a friendly face.",

            ],

            "Delighted":[
                "Thank goodness it's you! I thought the IRS was here again..."

            ],

            "Euphoric": [
                f"{user_name}My favorite person it's wonderful to see you!",
            ],
          
            "Starstruck":[
                "[Cadmus purrs and runs over to you]"
            ]
        }

        mood_greeting = all_greetings.get(self.mood, all_greetings["Neutral"])
        return random.choice(mood_greeting)
    
    def ascii_main(self):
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
                    """)

    def cadcorner_cutscene(self):
        screen_clear()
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
        pause_animation()
        typewriter("Gimme just a second...")
        pause_animation()
        typewriter("Sorry, hold on... Where is it...")
        pause_animation()
        print()
        typewriter("Ah HA!!!")
        pause_animation()
        screen_clear()

    def ascii_cadcorner(self):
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
                 .' _.--. `.   `~:~~~~~~:'
                 `-'     `. `.  :        :
                          :__: :________  :___
                      ;'xx:XXxxxxxxxxxx:xxxXXX:xx:
                    :::xx:XXXX:xxxxxxxxx:XXXXXX:xxx:.
                   ::xxx:XXX/X;xxxxxxxxxx:XXXXXX:xxx:.
           |||    ::xxx:XXX// xxxxxxxxxx// XXXXXX:xxx:.         []
         ||||||| ||xxxx:XX//   xxxxxxxx//   XXXXXX:xx||     .:||:|:||.
    ___    |||   ||xxx:XX//  0  xxxxxx// 0   XXXXX:xx||    .:||^:|:^||.
  ,'   `.. |||   `::xx:XXXXX:xxxx/ \\xxxxx:XXXXXXXX:xx:'    ::|:::V:::|:
  |     || |||    `::xx:XXXXX:xxx___Xxxx:XXXXXXXX:xx:'     `::|UUUUU:|'
  |R.I.P|| |||     `::xx:XXXXXxxxxxxxxxxxXXXXXXX:x::'       `::|::::|'
  |     ||'''''      `:xx:XX \/  \/  \/ \/XXXXX:xx:'       ''''''''''''
 '''''''''             `.x:XXXXxxxxxxxxxxXXXXxx;''
''''''''''''''''''''''   ~~~~~~~~~~~~~~~~~~~~~~   ''''''''''''''''''''''''
        """)

    def cad_sleep(self):
        screen_clear()
        print("""
          |\      _,,,---,,_
    ZZZzz /,`.-'`'    -.  ;-;;,_
         |,4-  ) )-,_. ,\ (  `'-'
        '---''(_/--'  `-'\_)
            """)
        
        pause_animation()
        print("...")
        pause_animation()
        print("\nIs that a...")
        pause_animation()
        print("Cat?")
        time.sleep(2.5)

        print("\nPress Press ENTER to wake the cat...\n\n")

        stopAnim = threading.Event()

        def zAnim():
            z = "Z"
            while not stopAnim.is_set():
                print(f"\r{z}", end='', flush = True)
                z += "z"
                pause_animation()
        
        threadAnim = threading.Thread(target = zAnim)
        threadAnim.start()

        input()

        stopAnim.set()
        threadAnim.join()

        pause_animation()
        print("\nPlease...five more minutes...")
        pause_animation()
        print("...\n")
        pause_animation()

        screen_clear()

        self.ascii_main()
        typewriter("\nAh hello new one, please forgive my little slumber..." + "\nI am Cadmus, welcome to my humble Creation Corner!\n")
        pause_animation()

cadmus = Cadmus()

#===================================================================================
#CHARACTER CREATION LOGIC
#===================================================================================

def manual():
    while True:
        screen_clear()
        print("Alright let's get started!\n\nFirst up, let's assign an energy type to your character for them to harness.")
        print("-"*100)
        charEnergy = random.choice(list(energy_types.keys()))
        print("🪫  Energy Type: ", charEnergy)
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            screen_clear()

    while True:
        screen_clear()
        charClass = input("Alright let's get started!\n\nWhat's your character's class? (Mage, Warrior, Rogue, etc.): ").title()
        print(charClass)
        if charClass in fullDict:
            print(f"Description: {fullDict[charClass]}")
            print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            screen_clear()
    
        
    while True:
        screen_clear() 
        charRace = input("What's your character's species?\n\n(Human, Orc, Draconian, etc.): ").title()
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            screen_clear()

    while True:
        screen_clear()
        charGender = input("What's your character's gender: ").title()
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            screen_clear()

    while True:
        screen_clear() 
        charMorale = input("Okay what's this character's morality?\n\nAre they good, evil, or more neutral: ")
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            screen_clear()

    while True:
        screen_clear() 
        charTrait = input("Every character has a unique trait that defines them. What's theirs: ")
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            screen_clear()

    while True:
        charName = input("Now finally, what's their name: ")
        print("-"*100)
        redo = input("\nAre you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == "":
            break
        else:
            screen_clear()

    print("-"*100)
    print("Alright, we're done, another character down!\n\nHere's the character you created:")
    time.sleep(2.0)
    screen_clear()
    print("Generating...")
    time.sleep(3.0)
    screen_clear()
    time.sleep(1.25)
    print("...")
    time.sleep(2.0)
    screen_clear()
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
    screen_clear()
    print("That's alright! I'll help you get started with a random character.\n\n" + "-"*100)
    time.sleep(1.0)
    print("\nGenerating Prompts...")
    time.sleep(1.25)

    while True:
        screen_clear()
        print("First up, let's assign an energy type to your character for them to harness.\n")
        print("-"*100)
        charEnergy = random.choice(list(energy_types.keys()))
        print("\n🪫  Energy Type: ", charEnergy)
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == '':
            break
        else:
            screen_clear()

    while True:
        screen_clear()
        print("Now let's get a gender for how your character identifies.\n")
        print("-"*100)
        charGender = random.choice(list(all_genders.keys()))
        print(f"\n💨 Gender: {charGender}\n")
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        pronouns = all_genders[charGender]
        if redo == '':
            break
        else:
            screen_clear()    

        
    while True:
        screen_clear()
        print("Here we'll generate your character's species. This is my favorite part!\n")
        print("-"*100)
        race_key = random.choice(list(all_races.keys()))
        charRace = random.choice(all_races[race_key])
        print(f"\n😶 Species: {charRace}\n")
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == '':
            break
        else:
            screen_clear()

    while True:
        screen_clear()
        print("This is where we determine how your character makes decisions.\n")
        print("-"*100)
        charMorale = random.choice(all_morales)
        print(f"\n🎓 Temperament: {charMorale}\n")
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == '':
            break
        else:
            screen_clear()

    while True:
        screen_clear()
        print("Here's a random name for your character.\n")
        print("-"*100)
        charName = genNames()
        print(f"\n📝 : {charName}\n")
        redo = input("Are you happy with this selection? (Press ENTER to Continue/Type ANYTHING to redo) -> ")
        if redo == '':
            break
        else:
            screen_clear()

    loreTemps = [
    f"One moment in the {charEnergy} was all it took to completely shift their mind into it.",
    f"Some creatures can't be described. They just are. Molded by the {charEnergy}.",
    f"Time long passed, they don't even remember their origin. Only the aftermath of the {charEnergy}.",
    f"How could {pronouns['Present']} be forgotten. The {charEnergy} sealed {pronouns['Refer']} fate long ago.",
    f"Through sheer will and chaos, {charEnergy} birthed the only being worthy of weilding it... {charName}",
    f"Cosmic entites swirl in a never-ending dance of {charEnergy}, causing meteors to fall, making way for {charName}, our One True Hero.",
]

    while True:
        screen_clear()
        print("Final step alert!! Let's get a class for your character, this'll determine the abilites they have.\n")
        print("-"*100)
        charTrait = random.choice(energy_types[charEnergy])
        tempClass = random.choice(all_classes)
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
            screen_clear()

    screen_clear()
    redo = input("\nAre you going to keep your creation or would you like to start over? \n(Press ENTER to Keep/Type ANYTHING to redo the whole character) -> ")
    if redo == '':
        pass
    else:
        auto()

    screen_clear()
    print("Alright, we're done!\nHere's the character you created:")
    print("-"*25)
    print("Generating...")
    time.sleep(2.0)
    screen_clear()
    print("...")
    time.sleep(1.25)
    print("...\n")
    screen_clear()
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
    break_line()
    pause_animation()
    print("\n")
    pause_animation()

    tutorial_text = """
Welcome to Character Creation! 🎨

In this mode you'll be creating unique characters for your adventures.

Here I'll guide you through:

 - Selecting an energy Type (like Flame, Ice, Dark, Light, etc)
 - Selecting a character class (Warrior, Rogue, Sorcerer, etc.)
 - Picking a species for your character (Human, Feline, Panda, etc.)
 - Defining a gender and temperament for your character (Good, Smart, Evil, Neutral, etc.)

And don't worry about typos or bad options, you can regenerate options till you're satisfied!

After creation, you'll be promted to save your character, to which they'll then be added to your Party and can be viewed through the Party Status mode.
"""
    if check_tutorial_complete("character_creation"):
        show_tutorial("Character Creation", tutorial_text)
    else:
        offer_tutorial("Character Creation", tutorial_text)
    
    typewriter("Let's get started with creation!\n\n")
    
    creating = True

    print("-"*100)

    while creating is True:
        qry = input("\n\nDo you know what kind of character you'd like to make? ")

        if any (word in qry.lower() for word in ["please", "thank you", "thanks"]):
            Cadmus.update_rep(+5, "Cadmus appreciates your manners! 😊")
        if any (word in qry.lower() for word in ["idiot", "shut up", "stupid", "bitch",]):
            Cadmus.update_rep(-5, "Cadmus doesn't tolerate that tone...")
        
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
            pause_animation()
            cadmus.ascii_main()
            main_menu()

#===================================================================================
#MAIN MENU AND SUBSEQUENT MODES
#===================================================================================

class casino:
    def __init__(self):
        self.games = {
            "Blackjack": self.blackjack,
            "Poker": self.poker,
            "Slots": self.slots,
        }

    def play_game(self, game_name):
        if game_name in self.games:
            self.games[game_name]()
        else:
            print(f"Game '{game_name}' not found.")

    def blackjack(self):
        print("Playing Blackjack...")
        # Implement Blackjack logic here
        ply_hand = random.randint(1, 21)
        ace = int(1)



    def poker(self):
        print("Playing Poker...")
        # Implement Poker logic here

    def slots(self):
        print("Playing Slots...")
        # Implement Slots logic here

def cadCorner():

    def black_market_menu():
        border()
        print("\n")
        print("Shop : ")
        print("\n")
        border()

    def corner_menu():
        border()
        print("\n")
        print("💰 Black Market | 🎲 Cadmus's Casino | 🥊 Fight Club | 📜 Quest Board")
        print("\n")
        border()

        selection = input("Pick a Mode, Any Mode: ")

        if any (word in selection.lower() for word in ["Black", "Market", "Black Market",]):
            screen_clear()
            cadCorner.black_market_menu()
        if any (word in selection.lower() for word in ["casino", "cadmus casino", "cadcasino", "cad casino"]):
            screen_clear()
            print("""
                              .-------.
                              |Jackpot|
                  ____________|_______|____________
                 |  __    __    ___  _____   __    |  
                 | / _\  / /   /___\/__   \ / _\   | 
                 | \ \  / /   //  //  / /\ \\\\ \  25|  
                 | _\ \/ /___/ \_//  / /  \/_\ \ []| 
                 | \__/\____/\___/   \/     \__/ []|
                 |===_______===_______===_______===|
                 ||*|\_     |*| _____ |*|\_     |*||
                 ||*|| \ _  |*||     ||*|| \ _  |*||
                 ||*| \_(_) |*||*BAR*||*| \_(_) |*||
                 ||*| (_)   |*||_____||*| (_)   |*|| __
                 ||*|_______|*|_______|*|_______|*||(__)
                 |===_______===_______===_______===| ||
                 ||*| _____ |*|\_     |*|  ___  |*|| ||
                 ||*||     ||*|| \ _  |*| |_  | |*|| ||
                 ||*||*BAR*||*| \_(_) |*|  / /  |*|| ||
                 ||*||_____||*| (_)   |*| /_/   |*|| ||
                 ||*|_______|*|_______|*|_______|*||_//
                 |===_______===_______===_______===|_/
                 ||*|  ___  |*|   |   |*| _____ |*||
                 ||*| |_  | |*|  / \  |*||     ||*||
                 ||*|  / /  |*| /_ _\ |*||*BAR*||*||              
                 ||*| /_/   |*|   O   |*||_____||*||        
                 ||*|_______|*|_______|*|_______|*||
                 |lc=___________________________===|
                 |  /___________________________\  |
                 |   |                         |   |
                _|    \_______________________/    |_
               (_____________________________________)
            """)
            pause_animation()
            typewriter("✅ Loading Cadmus's Casino...")
            pause_animation()
            cad_casino_menu()

    def cad_casino_menu():
        screen_clear()
        border()
        print()
        print("♣ Blackjack | ♠ Poker | 🎰 Slots | ")
        print()
        border()

    def cad_corner_cutscene():
        screen_clear()
        typewriter("""
           .      ..
   __..---/______//-----.        ((  )
 .".--.```|    - /.--.  =:    ( VROOM! ))  
(.: {} :__L______: {} :__; __--( __- -_= ) 
   *--*           *--*                     
    """)
        time.sleep(1.0)
        typewriter("✅ Traveling to Cadmus's Corner...")
        pause_animation()

        screen_clear()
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
        time.sleep(1.0)
        typewriter("✅ Traveling to Cadmus's Corner...")
        pause_animation()
        screen_clear()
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
        pause_animation()
        screen_clear()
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
        pause_animation()
        
        print("\n")
        break_line()

    cadmus.ascii_cadcorner()
    typewriter("\n" + cadmus.cad_greetings() + "\n")
    corner_menu()

def campaign_mode():
    typewriter("✅ Campaign Mode Selected")

def cadmus_chat():

    chatting = True

    hellos = [
        "Hey!",
        "Hello!",
        "Hi!",
    ]

    chat_patterns = {
        "greetings":{
            "keywords":[""],
            "handler":["how_are_you_handle"]
        }
    }

    def cadmus_chat_opener():
        cadmus.ascii_main()
        break_line()
        typewriter("\nOh you want to chat with me? 😸")

    def chat_loop():
        while chatting:
            chat = input("\nWhat's on your mind? ")

            if any (word in chat.lower() for word in ["please", "thank you", "thanks"]):
                cadmus.update_rep(+5, "Cadmus appreciates your manners! 😊")
            if any (word in chat.lower() for word in ["idiot", "shut up", "stupid", "bitch",]):
                cadmus.update_rep(-5, "Cadmus doesn't tolerate that tone...")

            if any (word in chat.lower() for word in ["how are you doing", "how are you", "how you been", "whats up", "what up"]):
                    print("🙀\nMy... I can't remember the last time someone asked me that. I'm doing absolutely amazing, thank you!")
                    cadmus.update_rep(+10, "Cadmus loves your thoughtfullness!")
                    howYou = input("How are you? ")
                    if any (word in howYou.lower() for word in ["bad", "terrible", "not good", "ass", "shitty", "shit", "horrible",]):
                        print("😢 I'm sorry gangimus prime I hate that for you.")
                        cadmus.update_rep(+2, "Cadmus appreciates your honesty!")
                    if any (word in howYou.lower() for word in ["good", "decent", "amazing", "great", "fantastic", "phenomenal", "stupendous"]):
                        print("I love that for you!")
                    else:
                        pause_animation()
                        print("...")
                        pause_animation()
                        print("uhhh")

            if any (word in chat.lower() for word in ["hello"]):
                print(random.choice(hellos))
                pause_animation()
            if any (word in chat.lower() for word in ["whats your favorite color", "you got a favorite color", "is there a color you like", "you like any colors"]):
                print("Ooooh that's a tough one! I think I'd have to go with a nice..." + pause_animation() + "lime green. Yes, that color is truly mezmerizing.")
            if any (word in chat.lower() for word in ["love you"]):
                print("😳"+"\n")

            if any (word in chat.lower().strip("'") for word in ["bye", "goodbye", "see ya", "see you", "peace out", "im out", "im leaving"]):
                chatting = False
                screen_clear()



def party_status():
    screen_clear()
    print("="*100 + "\n")
    print("""
   _                             .-.
  / )  .-.    ___          __   (   )
 ( (  (   ) .'___)        (__'-._) (
  \ '._) (,'.'               '.     '-.
   '.      /  "\               '    -. '.
     )    /   \ \   .-.   ,'.   )  (  ',_)    _
   .'    (     \ \ (   \ . .' .'    )    .-. ( \\
  (  .''. '.    \ \|  .' .' ,',--, /    (   ) ) )
   \ \   ', :    \    .-'  ( (  ( (     _) (,' /
    \ \   : :    )  / _     ' .  \ \  ,'      /
  ,' ,'   : ;   /  /,' '.   /.'  / / ( (\    (
  '.'      "   (    .-'. \       ''   \_)\    \\
                \  |    \ \__             )    )
              ___\ |     \___;           /  , /
             /  ___)                    (  ( (
             '.'                         ) ;) ;
                                        (_/(_/
          
                           888            
                           888            
    88888b.  8888b. 888d888888888888  888 
    888 "88b    "88b888P"  888   888  888 
    888  888.d888888888    888   888  888 
    888 d88P888  888888    Y88b. Y88b 888 
    88888P" "Y888888888     "Y888 "Y88888 
    888                               888 
    888                          Y8b d88P 
    888                           "Y88P"
          """)
    print("="*100 + "\n")
    typewriter("✅ Here's your currenty party: ")
    print("\n" + "-"*100)
    pause_animation()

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

def main_menu():
    menu = True

    while menu is True:
        print("") 
        print("="*100)
        print("\n\n")
        print("🏪 Cadmus's Corner | 📒 Campaign Mode | 🎭 Character Creation | 📚 Character List | 🗣 Chat with Cadmus")
        print("\n\n")
        print("="*100)
        print("\n")
        mode = input("Select a Mode to Play: ")
        if any (word in mode.lower() for word in ["cadmus corner", "cadmus's corner", "corner", "cad corner", "cadcorner", "cadmuscorner"]):
            screen_clear()
            cadCorner()
        elif any (word in mode.lower() for word in ["character create", "character creation", "creation", "create"]):
            screen_clear()
            creation()
        elif any (word in mode.lower() for word in ["campaign", "campaign mode", "story"]):
            screen_clear()
            campaign_mode()
        elif any (word in mode.lower() for word in ["chat", "cadmus", "chat with cadmus"]):
            screen_clear()
            cadmus_chat()
        elif any (word in mode.lower() for word in ["all characters", "characters", "created characters", "character list", "character list", "all"]):
            screen_clear()
            party_status()
        elif any (word in mode.lower() for word in ["exit", "quit", "leave", "end"]):
            menu = False
            exit
        else:
            screen_clear()
            cadmus.ascii_main()
            print("-"*100 + "\n")
            print(cadmus.cad_greetings())
            
def achievements():
    print("xxx")

def hiddenInteraction():
    print("xxx")

#==========================================================
# ACTUAL PORTION TO MAKE ALL THIS RUN
#==========================================================

home_dir = os.path.expanduser("~")
file_marker = os.path.join(home_dir, ".cgenFirstRun")

if not os.path.exists(file_marker):
    with open(file_marker, "w") as f:
        cadmus.cad_sleep()
        f.write("initialized")
else:
    screen_clear()
    cadmus.ascii_main()
    print("-"*100 + "\n")
    typewriter(cadmus.cad_greetings())
    main_menu()

    