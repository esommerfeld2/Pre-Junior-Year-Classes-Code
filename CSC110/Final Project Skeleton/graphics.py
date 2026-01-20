"""
Graphics Module
Runs all graphics for the game
"""
import time
import jzgraphics
import random

def background_creater():
    """
    Creates the backgrounds
    Input: none
    Output: list of backgrounds
    """
    #choose color
    #set up land
    #draw clouds
    #assign above elements to background 1
    #move everything over a set amount
    #generate new land in empty space
    #assign everything to background 2
    #make list of all the backgrounds
    pass

def bunny():
    """
    Loads the bunny onto the game screen
    Input: none
    Output: none
    """
    #load bunny into game
    #puts bunny on the right area of screen
    pass

def timer():
    """
    Starts the timer
    Input: none
    Output:none
    """
    #t0= time.time() to start timer
    #updates on background screen
    pass

def bush():
    """
    Loads the bush onto the game screen
    Input: none
    Output:none
    """
    #loads image of bush
    #moves with background
    pass

def burrow():
    """
    Loads the burrow onto the game screen
    Input: none
    Output: none
    """
    #loads image of burrow
    #moves with background
    pass

def game_screen():
    """
    loads the game screen, displays background and bunny, moves background, generates random obstacles
    Input: no input
    Output: your score, as an integer
    """
    #bunny()
    #make sure that bush/burrow is defined before we try to move it
    #timer()
    #While true:
    #for range(10) of the list of backgrounds:
        #load background with i index
        #if bush/burrow exists move it
        #num= random.randomint(1,2)
            #if num == 1:
                #bush()
            #if num ==2 :
                #burrow()
        #check_bunny_move()
        #update timer
        #if bunnt hits burrow or bush end the loop
            #end timer
            #return score
    pass

def check_bunny_move():
    """
    checks if the user has hit the up arrow or down arrow
    Input: up arrow or down arrow
    Output: True/False= if true- game continues they have touched the up/down arrow, if false- game ends they haven’t touched the up/down arrow.
    """
    #if up arrow is touched
    #move bunny up for a length of time
    #if down arrow is touched
    #move bunny down for a length of time
    pass
