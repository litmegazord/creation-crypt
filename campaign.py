# PP Character Creator

import os

from data.user import real_name

from data.utils import typewriter, typewriter_HIM, border, break_line, pause_animation, screen_clear

from display.menus import main_menu

from systems.cadmus import Cadmus
cadmus = Cadmus()

def welcome_scene():
    screen_clear()

    typewriter_HIM("\nOh!")
    pause_animation()
    typewriter_HIM("It's a new face!") 
    pause_animation() 
    typewriter_HIM("Hello!")
    pause_animation()
    typewriter_HIM("\nDo not be afraid, please make yourself at home!\nI know this is a little disorienting so let me explain a couple things.")
    pause_animation()
    typewriter_HIM("""
You've found yourself in what I call the Realm of Creation.
This existential pocket is a peaceful place home to a never-ending number of amazing creatures and beings.

Here, everyone is accepted, and everyone has a home. Neighbors partake in conversation and coexist in harmony, regardless of background or ideology.
                   
There's also much room for fun, if you know how to ask and where to look...
                   """)
    pause_animation()
    pause_animation()
    pause_animation()
    typewriter_HIM("Go young one!") 
    pause_animation()
    pause_animation()
    typewriter_HIM("Go out and explore what this realm has to offer. And make sure to tell the ruler I say hello.")
    typewriter_HIM("\nHa") 
    pause_animation(), 
    typewriter_HIM("haha")
    pause_animation(), 
    typewriter_HIM("hahaha")
    pause_animation()
    typewriter_HIM("...")
    pause_animation()
    typewriter_HIM("I should leave before he wakes up...")
    typewriter_HIM(f"\nNice talking to ya {real_name.title()}!")

    pause_animation()
    pause_animation()
    screen_clear()

#==========================================================
# ACTUAL PORTION TO MAKE ALL THIS RUN
#==========================================================
home_dir = os.path.expanduser("~")
file_marker = os.path.join(home_dir, "PrimordialParables", ".PP_initialized")

if not os.path.exists(file_marker):
    with open(file_marker, "w") as f:
        welcome_scene()
        cadmus.cad_sleep()
        f.write("primordial parable initialized")
        main_menu()
else:
    screen_clear()
    cadmus.ascii_main()
    break_line()
    typewriter(cadmus.cad_greetings())
    print()
    main_menu()

    