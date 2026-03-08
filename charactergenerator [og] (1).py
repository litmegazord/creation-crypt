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
               "Trickster": "You Trick",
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
               "Fairy": "The magical woodland creatures",
              #^ranger
               }

all_classes = [
    "Paladin", "Brawler", "Berserker", "Warrior", "Boxer", "Martial Artist", "Grappler", "Tank",
    #^warrior
    "Assassin",  "Master", "Pirate", "Fairy", "Thief", "Scout", "Rogue", "Trickster", "Spiritwalker", 
    #^rogue
    "Archer", "Gunner", "Slinger", "Yo-Yo Enthusiast", "Beast Master", "Creature Tamer",
    #^ranger
    "Sorcerer", "Alchemancer", "Necromancer", "Summoner",
    #^mage
              ]

energy_types = {
    "🔮 Divine":["Divine", "Holy", "Mystical"],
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
    "🪨 Geological":["Geological", "Rocky", "Earth", ],
    "💨 Wind":["Breezy", "Wind", "Airy", ],
    "⚡ Electric":["Electrifying", "Shocking", "Storm", "Electric"], 
    "🌟 Plasma":["Shooting",], 
    "🧊 Ice":["Freezing", "Frosty", "Frost"],
    #^elemental
    "👟 Kinesis Shift":["Zoomy", "Speedy", "Quick"],
    "💪🏽 Strength Enhance":["Mighty",],
    "🧠 Intelligence Boost":["Thoughtful",],
    "⚖️ Mass Alignment":["Heavy", "Massive",],
    "🫨 Resonance":["Resonant"],
    #^enhancement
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

all_morales = ['Good', 'Evil', 'Neutral', "Lawful", "Chaotic", "Peaceful"]

all_genders = {
    "Male":{"Present":"he",
            "Refer":"him",
            "Possess":"his"}, 
    "Female":{"Present":"she",
            "Refer":"her",
            "Possess":"hers"},
    "Non-gendered":{"Present":"they",
            "Refer":"them",
            "Possess":"their"}
}

all_races = {
    "Avians":{
        "Anseriformes":["Duck", "Goose", "Swan",],
        "Raptors":[ "Bald Eagle", "Red-Tailed Hawk", "Owl", ],
        "Galliformes":["Chicken", "Turkey", "Quail", "Pheasant"],
        "Passeriformes":["Bluejay", "Cardinal", "Mockingbird", "Robin", "Crow", "Raven", "Parrot"],
    },
    "Sapiens":{
        "Common":["Homo Sapien", "Cyber-Human", "Giant (Homo Sapien)", "Dwarf (Homo Sapien)", ],
    },
    "Beasts":{
        "Canines":["Coyote", "Wolf", "Fox", "Jackal", "Dog"],
        "Cervids":["Deer", "Elk", "Moose", "Caribou"],
        "Felines":["Calico Cat", "Tiger", "Lion", "Snow Leopard", "Jaguar"],
        "Marsupials":["Koala", "Oppossum", "Racoon", "Wombat"],
        "Rodents":["Squirrel", "Beaver", "Porcupine", "Echidna", "Gopher", "Hedgehog", "Rat", "Mouse"],
    },
    
            }

unlockable_races = {
    "Avians":{
        "Anseriformes":["Mallard", "Wood Duck", "Mandarin Duck", "Rouen Duck"],
        "Apodiformes":["Sparrow", "Finch", "Warbler", "Swallow", "Titmouse", "Chickadee", "Hummingbird",],
        "Charadriiformes":["Seagull", "Puffin", "Albatross",],
        "Sphenisciformes":["Macaroni Penguin", "Emperor Penguin", "Chinstrap Penguin", "Rockhopper Penguin",],
    },
    "Beasts":{
        "Bovines":["Bison", "Yak", "Bull", "Ox", "Buffalo", "Cow", "Goat", "Sheep"],
        "Chiroptera":["Fruit Bat", "Vampire Bat", "Bat"],
        "Equids":["Horse", "Zebra", "Donkey", "Mule",],
        "Lagamorphs":["Rabbit", "Hare", "Pika",],
        "Suidae":["Pig", "Hog", "Boar"],
        "Macropods":["Kangaroo", "Wallaby",],
        "Monotremes":["Echidna", "Platypus"],
    },
    "Custom":[],
    "Sapiens":{
        "Uncommon":["Elf", "Dwarf", "Gnome", "Fairy", "Orc", "Giant", "Lizardkin", "Draconian"],
        "PPSapien":["Draconian", "Lizardkin", "Sharkkin", "Thallassian",],
        "Archaic":["Neanderthal", "Denisovan", "Homo Erectus", "Homo Habilis"]
    },
    "God-level":{
        "Elemental":["Archangel", "Hellion", "Elemental", "Voiddwellers", "God"],

    },
    "Insectoid":{
        "Arachnid":["Spider", "Scorpion", "Mite"],
        "Formicidae":["Ant", "Termite"],
        "Colioptera":["Centipede", "Millipede", "Beetle", "Bee",],
        "Diptera":["Fly", "Mosquito", "Gnat"],
        "Lepidoptera":["Butterfly", "Moth"],
        "Hemiptera":["Aphid", "Cicada"],
        "Isopoda":["Pillbug", "Horseshoe Crab", ],
        "Blattodea":["Cockroach", "Termite"],
        "Psocodea":["Louse"],
        "Hymenoptera":["Ant", "Bee", "Wasp"],
    },
    "Botanic":{
        "Trees":["Tree",],
        "Bushes":["Shrub", "Rose Bush"],
        "Flowers":["Sunflower", "Orchid", "Lotus", ],
        "Cacti":["Cactus", "Succulent"],
        "Vegetables":["", "", "", "Spinach", "Lettuce"],
        "Root Vegetables":["Carrot", "Potato", "Onion", "Sweet Potato", "Beet", "Parsnip", "Turnip", "Rutabaga", "Radish"],
        "Fruits":["Apple", "Orange", "Banana", "Grape", "Strawberry", "Watermelon", "Pomegranate", "Pumpkin", "Chili Pepper", "Coconut"],
        "Misc. Plants":["Venus Flytrap", "Kelp", "Cannabis"],
                                      },
    "Microscopic":{
        "Eukaryotes":["Ameba", "Virus", "Bacteria", "Tardigrade",],
    },
    "Inanimate":{
        "Items":["Boulder", "Book", "Playstation 2", "Bottle", "Juicebox"],
        "Things":["House", "2017 Red & Black Bugatti Chiron", "Mahogany Desk"]
    },
    "Reptilian":{
        "Reptile":["Alligator", "Crocodile", "Serpent", "Chameleon", "Iguana"],
    },
    "Humanoid":{
        "Monkey":["Probiscis Monkey", "Gorilla", "Golden Snub-nosed Monkey", "Troll",],      
    },    
    "Aquatic":{
        "Marine":["Anglerfish", "Sharkkin", "Crustacean", "Thalassian", "Octopus", "Squid", "Fish", "Mermaid", "Siren", "Shark"],
               },
    "Prehistoric":{
        "Saurian":["Dinosaur", "Pterosaur", "Mammoth", "Saber-toothed Tiger", "Giant Sloth",],
    },
}

all_planets = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Draconima", "Aerth (Kepler-452b)", "Antashesh", "Ignatia"]

campaign_goals = {
    "Beast":["King of the jungle", "Top of the food chain", ""],
    "Sapien":["World domination", "Be cemented in legend", "Achieve eternal peace"],
    "Avian":["Rule the skies", "Have the largest nest", "Have the most beautiful feathers"],
    "God-Level":["Ascend to godhood", "Overthrow the current pantheon", "Create a new universe"],
    "Insectoid":["Swarm the world", "Have the largest hive",],
    "Botanic":["Have the largest root network", "Be the oldest living thing", ],
    "Microscopic":["Infect the most organisms", "Be the most resilient", "Get an organism as sick as possible without killing them"],
    "Inanimate":["Be the most expensive", "Be the most useful",],
    "Aquatic":["Rule the seas", "Have the largest school", "Have the most vibrant coral reef"],
    "Reptilian":["Rule the deserts", "Have the most venomous bite", "Have the most impressive scales"],
    "Prehistoric":["Be the largest", "Be the most ferocious", ""],
    "Humanoid":["Rule the world", "Be the most intelligent", "Have the most dexterity"],
}

campaign_maps = {

}

yes_check = ["yes", "y", "ye", "yuh", "sure", "absolutely", "definitely", "of course", "affirmative", "indeed", "certainly", "aye", "yeah"]

no_check = ["no", "n", "nah", "nope", "negative", "not really", "i dont think so", "nay", "naur", "dont really know", "neigh", "not sure"]

cad_nolike = ["idiot", "stupid", "shut up", "bitch", "moron", "loser", "dumb", "fool", "hate you", "fuck you", "dumbass"]

cad_dolike = ["love you", "please", "thanks", "thank you", "youre amazing"]

quit_check = ["quit", "exit", "q", "leave", "im done", "peace"]

ponder_phrases = ["Hmm...", "Let me think...", "How about...", "Maybe we go with...", "Perhaps...", "I'm thinking...", "Let's see...", "I'm thinking we try...", "Let's try...", "Maybe try..."]

hellos = ["hey", "hello", "hi", "sup", "whats up", "what up", "yo", "yur", "what it do", "whats good", "what good", "whats going on"]
 
chat_patterns = {
    "greetings":{
        "keywords":[hellos],
},
    "feelings":{
        "good_keywords":{
            "you look cool":[]
                },
        "bad_keywords":{"", cad_nolike},

},
    "inquiries":{
        "color_keywords":["favorite color", "favourite colour",]
},
    "unlocks":{
        "unlock_keywords":[]
},

        }

game_card_deck = 52

suits = ["❤️ Hearts", "♦️ Diamonds", "♣️ Clubs", "♠️ Spades"]

ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

poker_ranks = ["Pair", "Two Pair", "Three of a Kind", "Four of a Kind", "Straight", "Flush", "Straight Flush", "Royal Flush", "Full House", "High Card"]

#===================================================================================
# STAT LOGIC FOR FIGHT CLUB/CAMPAIGN/ETC.
#===================================================================================
all_stats = {
    "Beasts":{
        ""
    }
}



#===================================================================================
# UTILITY FUNCTIONS
#===================================================================================
def screen_clear():
    os.system("cls" if os.name == "nt" else "clear")

real_name = getpass.getuser().title()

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
        "Morale": charMorale,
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
            print(f"   Morale: {char['Morale']}")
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

def typewriter_HIM(text, delay=0.04):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def border():
    print("="*100)

def break_line():
    print("-"*100)

def pause_animation():
    time.sleep(2.0)

def confirm():
    print("\nAre you sure about this selection?")
    return input("\nPress ENTER to Continue... ")

def temp_save(charPart):
    creating_file = os.path.join(os.path.expanduser("~"), "PrimordialParables", "creation_sheet.txt")
    os.makedirs(os.path.dirname(creating_file), exist_ok=True)

    if os.path.exists(creating_file):
        try:
            with open(creating_file, "a", encoding="utf-8") as f:
                f.write(f"{charPart}\n")
        except Exception as e:
            print(f"\n❌ Error creating temp file: {e}\n")
            return None
    else:
        try:
            with open(creating_file, "w", encoding="utf-8") as f:
                f.write("--- Character Creation Sheet ---\n\n")
                f.write(border() + "\n\n")
                f.write(f"{charPart}\n")
        except Exception as e:
            print(f"\n❌ Error creating temp file: {e}\n")
            return None
    
def temp_save_clear():
    creating_file = os.path.join(os.path.expanduser("~"), "PrimordialParables", "creation_sheet.txt")
    os.makedirs(os.path.dirname(creating_file), exist_ok=True)

    if os.path.exists(creating_file):
        with open(creating_file, "w", encoding="utf-8") as f:
            pass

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
    typewriter(f"📚 {mode_name.title()} - T U T O R I A L\n")
    border()
    typewriter(tutorial_text)
    print()
    border()
    input("\nPress ENTER to Continue... ")
    screen_clear()
    mark_tutorial_complete(mode_name)

def offer_tutorial(mode_name, tutorial_text):
    print("\n💡 Press 'T' to view the Tutorial\n")
    print("Press ENTER to continue... \n")

    choice = input("-> ").lower()

    if choice == "t":
        show_tutorial(mode_name, tutorial_text)
        return True
    else:
        screen_clear()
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
                f"Nice to see you stopped by {get_username()}.",
                "Thanks for stepping in, what's the goal today?",
                "What can I do for you?",
                "What's on the agenda for today?",
                "Welcome back, what are we doing today?"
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
                f"Ah hello {get_username()}, good to see you!",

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
                f"{get_username()}My favorite person it's wonderful to see you!",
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

    def cadcornerBM_cutscene(self):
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

    def ascii_blackmarket(self):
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

    def ascii_cadcorner(self):
        print("""
                                 .-o=o-.
               ,  /=o=o=o=\ .--.
              _|\|=o=O=o=O=|    \\
          __.'  a`\=o=o=o=(`\   /
          '.   a 4/`|.-""'`\ \ ;'`)   .---.
            \   .'  /   .--'  |_.'   / .-._)
             `)  _.'   /     /`-.__.' /
              `'-.____;     /'-.___.-'
                       `'''`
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
        pause_animation()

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
        typewriter("\nAh hello new one, please forgive my little slumber..." + "\nI am Cadmus, welcome to my humble realm!\n")
        pause_animation()
        typewriter("Here, I create to my hearts content in everlasting peace. From enthralling stories to the most abstract characters you can imagine, everything creation has inherent value here.\n")
        pause_animation()

        get_username()

        typewriter(f"\nAh, {get_username()}, it's lovely to meet you!\n")

cadmus = Cadmus()

#===================================================================================
# CHARACTER CREATION LOGIC
#===================================================================================
class CharacterCreation:
    def stage1(self, auto=True):
        temp_save_clear()
        screen_clear()  
        while True:
            screen_clear()
            print("First up, let's assign an energy type to your character for them to harness.\n")

            if auto:
                typewriter(random.choice(ponder_phrases))
                break_line()
                charEnergy = random.choice(list(energy_types.keys()))
            else:
                charEnergy = random.choice(list(energy_types.keys()))

            print("\n🪫  Energy Type: ", charEnergy)

            response = confirm()
            if response == "":
                charPart = charEnergy
                temp_save(f"Energy: {charPart}")
                break
            else:
                screen_clear()
                continue

    def stage2(self, auto=True):
        screen_clear()
        while True:
            if auto:
                typewriter(random.choice(ponder_phrases))
                print()
                break_line()
                charGender = random.choice(list(all_genders.keys()))
            else:
                typewriter("What's your character's gender?")
                charGender = input("Enter gender: ").title()

            print(f"\n💨 Gender: {charGender}\n")
            
            response = confirm()
            if response == "":
                charPart = charGender
                temp_save(f"Gender: {charPart}")
                break
            else:
                screen_clear()
                continue

    def stage3(self, auto=True):
        screen_clear()
        while True:
            if auto:
                typewriter(random.choice(ponder_phrases))
                print()
                break_line()
                race_key = random.choice(list(all_races.keys()))
                subcat_key = random.choice(list(all_races[race_key].keys()))

                charRace = random.choice(list(all_races[race_key][subcat_key]))
            else:
                typewriter("What species is your character?")
                charRace = input("Enter species: ").title()
                if charRace not in all_races:
                    typewriter("That's a new one...")
                    all_races["Custom"].append(charRace)
                    time.sleep(1.0)
                    typewriter("I like the way you think!" + pause_animation() + "I'll add this species to the list so we can use it again in the future.")
                    pause_animation()

            print(f"\n😶 Species: {charRace}\n")
            
            response = confirm()
            if response == "":
                charPart = charRace
                temp_save(f"Species: {charPart}")
                break
            else:
                screen_clear()
                continue

    def stage4(self, auto=True):
        screen_clear()
        while True:
            screen_clear()
            typewriter("This is your character's morale faction, how your character makes decisions. Keep in mind this affects dialogue options and the ending of their stories!\n")
            break_line()

            if auto:
                typewriter(random.choice(ponder_phrases))
                charMorale = random.choice(all_morales)
            else:
                typewriter("What's your character's morale faction?")
                charMorale = input("Enter morale: ").title()

            print(f"\n🎓 Morale: {charMorale}\n")
            
            response = confirm()
            if response == "":
                charPart = charMorale
                temp_save(f"Morale: {charPart}")
                break
            else:
                screen_clear()
                continue

    def stage5(self, auto=True):
        screen_clear()
        while True:
            if auto:
                typewriter(random.choice(ponder_phrases))
                break_line()
                charName = genNames()
            else:
                typewriter("What would you like to name your character?")
                charName = input("Enter name: ").title()

            print(f"\n📝 Name: {charName}\n")
            
            response = confirm()
            if response == "":
                charPart = charName
                temp_save(f"Name: {charPart}")
                break
            else:
                screen_clear()
                continue

    def stage6(self, auto=True):
        screen_clear()

        creating_file = os.path.join(os.path.expanduser("~"), "PrimordialParables", "creation_sheet.txt")
        os.makedirs(os.path.dirname(creating_file), exist_ok=True)

        charData = {}

        with open(creating_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                key, value = line.strip().split(": ", 1)
                charData[key] = value
            
        charName = charData["Name"]
        charEnergy = charData["Energy"]
        charRace = charData["Species"]
        charMorale = charData["Morale"]
        charGender = charData["Gender"]
        pronouns = all_genders[charGender]
            
        if charGender not in all_genders:
            pronouns = all_genders["Non-gendered"]

        loreTemps = [
        f"One moment in the {charEnergy} was all it took to completely shift their mind into it.",
        f"Some creatures can't be described. They just are. Molded by the {charEnergy}.",
        f"Time long passed, they don't even remember their origin. Only the aftermath of the {charEnergy}.",
        f"How could {pronouns['Present']} be forgotten. The {charEnergy} sealed {pronouns['Refer']} fate long ago.",
        f"Through sheer will and chaos, {charEnergy} birthed the only being worthy of weilding it... {charName}",
        f"Cosmic entites swirl in a never-ending dance of {charEnergy}, causing meteors to fall, making way for {charName}, our One True Hero.",
    ]
        while True:
            if auto:
                typewriter("Based on the energy type... " + random.choice(ponder_phrases))
                charTrait = random.choice(energy_types[charEnergy])
                tempClass = random.choice(all_classes)
                charClass = f"{charTrait} {tempClass}"
                charLore = random.choice(loreTemps)
            else:
                typewriter("What class is your character?")
                charClass = input("Enter class: ").title()
                charTrait = input("Enter trait (optional): ").title()
                charLore = input("Give me a brief summary on your character (optional): ")

                charClass = f"{charTrait} {charClass}"
                
            print(f"\n🏛️  Character Class: {charClass}")

            if charClass in fullDict:
                print(f"🗒️  Description: {fullDict[charClass]}\n")
            else:
                print(f"🗒️  Description: {charLore}\n")
            
            response = confirm()
            if response == "":
                charPart = charClass
                temp_save(f"Class: {charPart}")
                charPart = charLore
                temp_save(f"Lore: {charPart}")
                break
            else:
                screen_clear()
                continue

        save = input("\nWould you like to save your character? ").lower()

        if any (word in save for word in yes_check):
            saveCharacter(charName, charClass, charRace,  charGender, charMorale, charEnergy)
        elif any (word in save for word in no_check):
            typewriter("Weren't feeling this one? No worries, we'll keep them here in the corner for now...")
            temp_save_clear()
        else:
            pass

def creation():
    screen_clear()
    creating_file = os.path.join(os.path.expanduser("~"), "PrimordialParables", "creation_sheet.txt")
    os.makedirs(os.path.dirname(creating_file), exist_ok=True)

    charData = {}
    
    tutorial_text = """
Welcome to Character Creation! 🎨

In this mode you'll be creating unique characters for your adventures.

Here I'll guide you through:

 - Selecting an energy Type (e.g. Flame, Ice, Dark, Light, etc)
 - Selecting a character class (Warrior, Rogue, Sorcerer, etc.)
 - Picking a species for your character (Human, Feline, Panda, etc.)
 - Defining a gender and temperament for your character (Good, Smart, Evil, Neutral, etc.)

through a series of prompts which you can either answer manually or have me randomly generate for you.
Don't worry about typos or bad options because you can regenerate options till everything's just right! 

After creation, you'll be promted to save your character, to which they'll then be added to your Party and can be viewed through the Party Status mode.
"""
    if check_tutorial_complete("CharacterCreation"):
        show_tutorial("CharacterCreation", tutorial_text)
    else:
        offer_tutorial("CharacterCreation", tutorial_text)
    
    typewriter("\nLet's get started with creation!\n")
    
    creating = True

    break_line()

    while creating is True:
        qry = input("\nDo you know what kind of character you'd like to make? (Yes/No) -> ").lower()

        if any (word in qry for word in cad_dolike):
            Cadmus.update_rep(+5, "Cadmus appreciates your manners! 😊")
        if any (word in qry for word in cad_nolike):
            Cadmus.update_rep(-5, "Cadmus doesn't tolerate that tone... 😠")
        
        if any (word in qry for word in yes_check):
            CharacterCreation().stage1(auto=False)
        elif any (word in qry for word in no_check):
            CharacterCreation().stage1(auto=True)
        else:
            qry = False
            typewriter("I must've misexplained something, let's try this again.")
            
            while qry == False:
                qry = input(typewriter('Do you have an established idea for who your character may be? (Please Answer: Yes or No) -> ')).lower()
                if any (word in qry for word in yes_check):
                    qry = True
                    CharacterCreation().stage1(auto=False)
                elif any (word in qry for word in no_check):
                    CharacterCreation().stage1(auto=True)
                else:
                    qry = False
        
        screen_clear()
        typewriter("Now let's assign a gender (or lack thereof) to your character.\n")
        break_line()
        qry2 = input("Would you like to choose their gender yourself? (Yes/No) -> ").lower()
        if any (word in qry2 for word in yes_check):
            CharacterCreation().stage2(auto=False)
        else:
            CharacterCreation().stage2(auto=True)

        screen_clear()
        typewriter("Next up is your character's species. This is my favorite part!\n")
        break_line()
        qry3 = input("Would you like to choose their species yourself? (Yes/No) -> ").lower()
        if any (word in qry3 for word in yes_check):
            CharacterCreation().stage3(auto=False)
        else:
            CharacterCreation().stage3(auto=True)

        screen_clear()
        print("\nNow let's get into the character's mindset with their morale faction. Are they evil, chaotic, or lawful?\n")
        break_line()
        qry4 = input("Would you like to choose their morale faction yourself? (Yes/No) -> ").lower()
        if any (word in qry4 for word in yes_check):
            CharacterCreation().stage4(auto=False)
        else:
            CharacterCreation().stage4(auto=True)

        screen_clear()
        typewriter("Almost done, let's get a name for your character.\n")
        break_line()
        qry5 = input("Would you like to name your character yourself? (Yes/No) -> ").lower()
        if any (word in qry5 for word in yes_check):
            CharacterCreation().stage5(auto=False)
        else:
            CharacterCreation().stage5(auto=True)

        screen_clear()
        typewriter(f"Final step alert!! Let's get their fighting style and a little bit of lore to add to the character's story for later.\n")
        break_line()
        qry6 = input("Would you like to choose their class and lore yourself? (Yes/No) -> ").lower()
        if any (word in qry6 for word in yes_check):
            CharacterCreation().stage6(auto=False)
        else:
            CharacterCreation().stage6(auto=True)

        screen_clear()
        typewriter("Alright, we're done!\nHere's the character you created: ")
        break_line()
        print("\nGenerating...")
        pause_animation()
        print("\n...")
        pause_animation()
        print("\n...")
        pause_animation()
        screen_clear()

        try:
            with open(creating_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    key, value = line.strip().split(": ", 1)
                    charData[key] = value
                
            charName = charData["Name"]
            charEnergy = charData["Energy"]
            charClass = charData["Class"]
            charRace = charData["Species"]
            charMorale = charData["Morale"]
            charGender = charData["Gender"]
            pronouns = all_genders[charGender]
            charLore = charData["Lore"]
                
            if charGender not in all_genders:
                pronouns = all_genders["Non-gendered"]
            typewriter(f"""

{charName}
---------------------------------------
{charEnergy} - Energy
{charClass} - Class
{charRace} - Species
{charGender} - Gender
{charMorale} - Morality
---------------------------------------
{charLore}              
                   """)
        except Exception as e:
            typewriter(f"Error loading character data: {e}")
            charEnergy = "Unknown"
            charGender = "Unknown"
            charRace = "Unknown"
            charMorale = "Unknown"
            charName = "Unknown"
            charClass = "Unknown"
            charLore = "No lore available."
            #put achievement unlock here for "Unknown Results" and add the unknown character to the saved characters lis
            typewriter(f"""

{charName}
---------------------------------------
{charEnergy} - Energy
{charClass} - Class
{charRace} - Species
{charGender} - Gender
{charMorale} - Morality
---------------------------------------
{charLore}              
                   """)

        again = input("Would you like to create another character? ").lower().strip("""\/<>,.?:;'[{]}`"!~@#$%^&*)(-_=+)|""")
        if any (word in again for word in yes_check):
            creation()
        else:
            print("Thanks for stopping by!")
            pause_animation()
            screen_clear()
            cadmus.ascii_main()
            main_menu()

#===================================================================================
#USER DATA
#===================================================================================
def get_username():
    username_file = os.path.join(os.path.expanduser("~"), "PrimordialParables", "username.txt")
    os.makedirs(os.path.dirname(username_file), exist_ok=True)

    if os.path.exists(username_file):
        with open(username_file, "r", encoding="utf-8") as f:
            return f.read()
    else:
        typewriter("Do you have a name you would like me to call you by?")
        username = input("Enter your name: ")
        with open(username_file, "w") as f:
            f.write(username)
        return username

#===================================================================================
#MAIN MENU, WELCOME SCREEN, AND SUBSEQUENT MODES
#===================================================================================
def casino_load_screen():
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
    screen_clear()

class casino:
    def __init__(self):
        self.games = {
            "Blackjack": self.blackjack,
            "Poker": self.poker,
            "Slots": self.slots,
        }

    def load_chips(self):
        save_dir = os.path.join(os.path.expanduser("~"), "PrimordialParables")
        chips_file = os.path.join(save_dir, "player_casinochips.json")
        
        if os.path.exists(chips_file):
            try:
                with open(chips_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return data.get("chips", 1000)
            except:
                return 1000
        else:
            return 1000

    def card_value(rank: str) -> int:
        if rank in ["J", "Q", "K"]:
            return 10
        if rank == "A":
            return 11
        return int(rank)

    def blackjack(self):
        print("Loading Blackjack...")

        pause_animation()

        

        
        # Implement Blackjack logic here

    def poker(self):
        print("Loading Poker...")
        # Implement Poker logic here

    def slots(self):
        print("Loading Slots...")
        # Implement Slots logic here

def black_market_shop():
    available_items = {

    }

def black_market_menu():
    screen_clear()
    cadmus.ascii_blackmarket()
    border()
    print("\n")
    print("Shop : ")
    print("\n")
    border()

def black_market_load():
    screen_clear()
    typewriter("✅ Accessing the Black Market...")
    pause_animation()
    screen_clear()

def corner_menu():
    screen_clear()
    cadmus.ascii_cadcorner()
    border()
    print("\n")
    print("💰 Black Market | 🎲 Cadmus's Casino | 🥊 Fight Club | 📜 Quest Board ")
    print("\n")
    border()

    selection = input(typewriter("Pick a Mode, Any Mode: ")).lower().strip("""\/<>,.?:;'[{]}`"!~@#$%^&*)(-_=+)|""")

    if any (word in selection for word in ["black", "market", "💰", "bm"]):
        screen_clear()
        cadCorner.black_market_menu()
    if any (word in selection for word in ["casino", "cadmus casino", "cad casino", "🎲", "cc"]):
        casino_load_screen()
        cad_casino_menu()

def cad_casino_menu():
    screen_clear()
    border()
    print()
    print("♣️ Blackjack | 🎲 Dice | ♦️ Poker | 🛞 Roulette | 🎰 Slots | ♠️ Spades")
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
    pause_animation()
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
    pause_animation()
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
    screen_clear()
    
def cadCorner():
    cadmus.ascii_cadcorner()
    typewriter("\n" + cadmus.cad_greetings() + "\n")
    corner_menu()

def campaign_mode():
    typewriter("✅ Campaign Mode Selected")

class Chatty:
    def chat_opener():
            typewriter("\nOh you want to chat with me? 😸")
            

    def cadmus_chat():
        tutorial_text = """
Welcome to the chat!

Here you and I can have casual conversations about anything on your mind. 
You can ask me questions about myself, tell me about your day, or if you get lost, you can ask me how to progress.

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
                cadmus.ascii_main()

                main_menu()

            else:
                pause_animation()
                print("...")
                pause_animation()
                print("uhhh")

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
        print() 
        border()
        print("\n\n")

        print("🏪 Cadmus's Corner | 📒 Campaign Mode | 🎭 Character Creation | 📚 Character List | 🗣️  Chat with Cadmus")

        print("\n\n")
        border()
        print()

        mode = input(typewriter("Select a Mode to Play: ")).lower()

        if any (word in mode for word in ["cadmus corner", "cadmus's corner", "corner", "cad corner", "cadcorner", "cadmuscorner"]):
            screen_clear()
            cadCorner()

        elif any (word in mode for word in ["character create", "character creation", "creation", "create"]):
            screen_clear()
            creation()

        elif any (word in mode for word in ["campaign", "campaign mode", "story"]):
            screen_clear()
            campaign_mode()

        elif any (word in mode for word in ["chat", "cadmus", "chat with cadmus"]):
            screen_clear()
            Chatty.cadmus_chat()

        elif any (word in mode for word in ["all characters", "characters", "created characters", "character list", "character list", "all"]):
            screen_clear()
            party_status()

        elif any (word in mode for word in quit_check):
            menu = False
            exit
        else:
            screen_clear()
            cadmus.ascii_main()
            break_line()
            print()
            print(cadmus.cad_greetings())

def welcome_scene():
    screen_clear()
    border()

    typewriter_HIM("\nOh look it's a new face! Hello!")
    typewriter_HIM("\nWelcome in, welcome in. Please make yourself at home.")
    pause_animation()
    typewriter_HIM("\nI know this is a little disorienting so let me explain a few things to help you feel more comfortable.")
    typewriter_HIM(f"""
    \nThis is a text-tool I created to aid in the development of my Universe and to indulge in deeper storytelling/creation.
Think of this as a place where you can flex your creativity and create some interesting experiences. 
Everything you do here is by your design. Take your time and dive into dialogue with everyone, be creative, have fun!
                   """)
    pause_animation()
    typewriter_HIM("There are a few modes to explore, each with their own unique purpose. Check em out, you can even chat with the ruler of this realm!")
    typewriter_HIM(f"Speaking of... Let me get outta here before I wake him up... \nHave fun {real_name.title()}!")

    border()
    
    pause_animation()

def achievements():
    print("xxx")

def hiddenInteraction():
    print("xxx")

#==========================================================
# ACTUAL PORTION TO MAKE ALL THIS RUN
#==========================================================
home_dir = os.path.expanduser("~")
file_marker = os.path.join(home_dir, ".PP_initialized")

if not os.path.exists(file_marker):
    with open(file_marker, "w") as f:
        welcome_scene()
        cadmus.cad_sleep()
        f.write("parable initialized")
        main_menu()
else:
    screen_clear()
    cadmus.ascii_main()
    break_line()
    print()
    typewriter(cadmus.cad_greetings())
    main_menu()

    