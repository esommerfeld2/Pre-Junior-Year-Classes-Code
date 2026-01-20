"""
Created on Thu Apr  4 11:00:49 2024

@author: pablofrankbolton
"""
import mod_utility

def top_menu(filename):
    """ Repeatedly show menu until "quit" or "play" is chosen """

    while True:
        print("Pre-Loop Options")
        print(16*"-")
        print("\tIf you want to create a file, press \'f\'")        
        print("\tIf you want to see the high scores, press \'s\'")
        print("\tIf you want to just play, press \'p\'")
        print("\tIf you want to quit, press \'q\'")
        reply = input("Your choice? (f,q,s,p): ")
        # I want to assign False to repeat IF reply is not "y"
        if reply == "f":
            print("\n*** This is a placeholder... should make: data.txt ***")
            print("*** This lets you test a pre-filled data.txt ***\n")
            continue
        elif reply == "p":
            print("Moving on to the Game!")
            break        
        elif reply == "s":
            score_dict = mod_utility.get_file_info(filename)
            mod_utility.print_dictionary (score_dict)
        elif reply == "q":
            print("Quiting")
            quit()
        else:
            print("Please pick one of the options!")
            continue