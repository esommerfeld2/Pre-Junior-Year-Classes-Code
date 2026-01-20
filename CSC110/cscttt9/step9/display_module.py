#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DISPLAY module

Has all the input-output functions for the console. 
    
Created on Sun Nov  3 11:56:56 2024

@author: pfrank
"""

import graphics



# ----------------------------------------------------------------------------
#  GLOBALS FOR: HOLDING EACH SCREEN ELEMENTS
# ----------------------------------------------------------------------------
WINDOW_WIDTH, WINDOW_HEIGHT = 600, 400  # window size
BUTTON_WIDTH = WINDOW_WIDTH/5           # width of screen cell wrt window width
BUTTON_HEIGHT = WINDOW_HEIGHT/5         # length of screen cell wrt window length
window = None               # window where graphics elements are drawn
top_menu_elements = {}      # graphics elements linked to the top menu
name_input_elements = {}    # graphics elements linked to the name input screen
diff_menu_elements ={}      # graphics elements linked to the diff menu
grid_elements = {}          # graphics elements linked to the grid
shapes_elements = {}        # graphics elements linked to the X and O moves
end_menu_elements = {}      # graphics elements linked to the end menu
high_scores_elements = {}   # graphics elements linked to the high scores



# ----------------------------------------------------------------------------
#  FUNCTIONS FOR: INITIALIZING SCREEN ELEMENTS
# ----------------------------------------------------------------------------
def init_window():
    """ Initializes the graphics window """
    global window
    window = graphics.GraphWin("Simple Breakout", WINDOW_WIDTH, WINDOW_HEIGHT)
    # Sets the coordinate system
    window.setCoords(0,0, WINDOW_WIDTH, WINDOW_HEIGHT)   
    window.setBackground("white")
    
def init_top_menu():
    """ Initializes the top menu elements 
    
    Note the planned locations with respect to the globals: WINDOW_WIDTH, WINDOW_HEIGHT
    
    TOP_MENU Configuration:

    <----- WINDOW_WIDTH ----->
     -----------------------------   ^           BUTTON_WIDTH
    |        TOP MENU LABEL       |  |             <---->
    |      -----*      -----@     |  |              -----  ^       
    |     |  1  |     |  2  |     |  |             |     | | BUTTON_HEIGHT   
    |     +-----      o-----      |  |              -----  v   
    |                             | WINDOW_HEIGHT 
    |      -----e      -----b     |  |
    |     |  3  |     |  4  |     |  |
    |     s-----      a-----      |  |
    |                             |  |
     -----------------------------   v
    0,0

    """
    global top_menu_elements

    
    # placed cntered at letter "U" of "TOP MENU LABEL"
    top_menu_label = graphics.Text(graphics.Point(WINDOW_WIDTH/2,WINDOW_HEIGHT-BUTTON_HEIGHT/2), 
                                   "TOP MENU")
    
    # see locations marked by "+" (lower left) and "*"(top right)
    pvp_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*2, WINDOW_HEIGHT - BUTTON_HEIGHT))
    # placed cntered at button 1 of the top menu
    pvp_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "Player Vs Player")
    
    # see locations marked by "o" (lower left) and "@"(top right)
    pvc_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*3, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*4, WINDOW_HEIGHT - BUTTON_HEIGHT))
    # placed cntered at button 2 of the top menu
    pvc_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "Player Vs Computer")
    
    # see locations marked by "s" (lower left) and "e"(top right)
    hs_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH, BUTTON_HEIGHT), 
                                    graphics.Point(BUTTON_WIDTH*2, BUTTON_HEIGHT*2))
    # placed cntered at button 3 of the top menu
    hs_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, BUTTON_HEIGHT*1.5), 
                                   "High Scores")
    
    
    # see locations marked by "a" (lower left) and "b"(top right)
    quit_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*3, BUTTON_HEIGHT), 
                                    graphics.Point(BUTTON_WIDTH*4, BUTTON_HEIGHT*2))
    # placed cntered at button 4 of the top menu
    quit_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, BUTTON_HEIGHT*1.5), 
                                   "Quit")
    
    # Build the top_menu_elements dictionary of (element_name, element_object) pairs
    top_menu_elements = dict( [ ("top menu title", top_menu_label),
                               ("pvp_button", pvp_button) , 
                               ("pvp_label", pvp_label),
                               ("pvc_button", pvc_button),  
                               ("pvc_label", pvc_label), 
                               ("hs_button", hs_button),   
                               ("hs_label", hs_label), 
                               ("quit_button", quit_button), 
                               ("quit_label", quit_label)
                               ] 
                             )



def init_name_input():
    """ Initializes the name input elements
    
    Note the planned locations with respect to the globals: WINDOW_WIDTH, WINDOW_HEIGHT
    
    NAME_INPUT Configuration:

    <----- WINDOW_WIDTH ----->
     -----------------------------   ^           BUTTON_WIDTH
    |        NAME INPUT LABEL     |  |             <---->
    |                  -----*     |  |              -----  ^       
    | Player 1 Name:  |     |     |  |             |     | | BUTTON_HEIGHT   
    |                 +-----      |  |              -----  v   
    |                             | WINDOW_HEIGHT 
    |                  -----b     |  |
    | Player 2 Name:  |     |     |  |
    |                 a-----      |  |
    |                             |  |
     -----------------------------   v
    0,0

    
    """
    global name_input_elements
    
    # placed cntered at letter "P" of "NAME INPUT LABEL"
    name_input_label = graphics.Text(graphics.Point(WINDOW_WIDTH/2,WINDOW_HEIGHT-BUTTON_HEIGHT/2), 
                                   "NAME INPUT \n After text input, click anywhere on the screen")
    
    # placed cntered at button 1 of the top menu
    p1_name_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "PLAYER 1 NAME: ")
    
    # see locations marked by "o" (lower left) and "@"(top right)
    p1_entry = graphics.Entry(graphics.Point(BUTTON_WIDTH*3, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 20 )
    # placed cntered at button 2 of the top menu
    # medium_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
    #                                "MEDIUM")
    p1_entry.setFill("white")

    # placed cntered at button 3 of the top menu
    p2_name_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, BUTTON_HEIGHT*1.5), 
                                   "PLAYER 2 NAME: ")
    
    
    # see locations marked by "a" (lower left) and "b"(top right)
    p2_entry = graphics.Entry(graphics.Point(BUTTON_WIDTH*3, BUTTON_HEIGHT), 20 )
    p2_entry.setFill("white")

    # # placed cntered at button 4 of the top menu
    # quit_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, BUTTON_HEIGHT*1.5), 
    #                                "Quit")
    
    # Build the top_menu_elements dictionary of (element_name, element_object) pairs
    name_input_elements = dict( [ ("name input title", name_input_label),
                               ("p1_name_label", p1_name_label) , 
                               ("p1_entry", p1_entry),
                               ("p2_name_label", p2_name_label) , 
                               ("p2_entry", p2_entry),
                               ] 
                             )



def init_diff_menu():
    """ Initializes the difficulty menu elements
    
    Note the planned locations with respect to the globals: WINDOW_WIDTH, WINDOW_HEIGHT
    
    DIFF_MENU Configuration:

    <----- WINDOW_WIDTH ----->
     -----------------------------   ^           BUTTON_WIDTH
    |     DIFFICULTY MENU LABEL   |  |             <---->
    |      -----*      -----@     |  |              -----  ^       
    |     |  1  |     |  2  |     |  |             |     | | BUTTON_HEIGHT   
    |     +-----      o-----      |  |              -----  v   
    |                             | WINDOW_HEIGHT 
    |      -----e      -----b     |  |
    |     |  3  |     |  4  |     |  |
    |     s-----      a-----      |  |
    |                             |  |
     -----------------------------   v
    0,0

    
    """
    global diff_menu_elements
    # button_width = WINDOW_WIDTH/5
    # BUTTON_HEIGHT = WINDOW_HEIGHT/5
    
    # placed cntered at letter "Y" of "DIFFICULTY MENU LABEL"
    diff_menu_label = graphics.Text(graphics.Point(WINDOW_WIDTH/2,WINDOW_HEIGHT-BUTTON_HEIGHT/2), 
                                   "DIFFICULTY MENU")
    
    # see locations marked by "+" (lower left) and "*"(top right)
    easy_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*2, WINDOW_HEIGHT - BUTTON_HEIGHT))
    # placed cntered at button 1 of the top menu
    easy_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "EASY")
    
    # see locations marked by "o" (lower left) and "@"(top right)
    medium_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*3, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*4, WINDOW_HEIGHT - BUTTON_HEIGHT))
    # placed cntered at button 2 of the top menu
    medium_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "MEDIUM")
    
    # see locations marked by "s" (lower left) and "e"(top right)
    hard_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH, BUTTON_HEIGHT), 
                                    graphics.Point(BUTTON_WIDTH*2, BUTTON_HEIGHT*2))
    # placed cntered at button 3 of the top menu
    hard_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, BUTTON_HEIGHT*1.5), 
                                   "HARD")
    
    
    # see locations marked by "a" (lower left) and "b"(top right)
    quit_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*3, BUTTON_HEIGHT), 
                                    graphics.Point(BUTTON_WIDTH*4, BUTTON_HEIGHT*2))
    # placed cntered at button 4 of the top menu
    quit_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, BUTTON_HEIGHT*1.5), 
                                   "Quit")
    
    # Build the top_menu_elements dictionary of (element_name, element_object) pairs
    diff_menu_elements = dict( [ ("diff menu title", diff_menu_label),
                               ("easy_button", easy_button) , 
                               ("easy_label", easy_label),
                               ("medium_button", medium_button),  
                               ("medium_label", medium_label), 
                               ("hard_button", hard_button),   
                               ("hard_label", hard_label), 
                               ("quit_button", quit_button), 
                               ("quit_label", quit_label)
                               ] 
                             )

def init_grid():
    """ Initializes the grid elements
    
    Note the planned locations with respect to the globals: WINDOW_WIDTH, WINDOW_HEIGHT
    
    GRID Configuration:

        <----- WINDOW_WIDTH ----->
     -----------------------------   ^           BUTTON_WIDTH
    |           GRID LABEL        |  |             <---->
    |      ----- ----- -----      |  |              ----  ^       
    |     |  1  |  2  |  3  |     |  |             |    | | BUTTON_HEIGHT   
    |      ----- ----- -----      |  |              ----  v   
    |     |  4  |  5  |  6  |     | WINDOW_HEIGHT 
    |      ----- ----- -----      |  |
    |     |  7  |  8  |  9  |     |  |
    |      ----- ----- -----      |  |
    |                             |  |
     -----------------------------   v
    0,0
    
    """
    global grid_elements
    # button_width = WINDOW_WIDTH/5
    # BUTTON_HEIGHT = WINDOW_HEIGHT/5
    
    # placed cntered at letter "Y" of "DIFFICULTY MENU LABEL"
    grid_label = graphics.Text(graphics.Point(WINDOW_WIDTH/2,WINDOW_HEIGHT-BUTTON_HEIGHT/2), 
                                   "TIC-TAC-TOE")
    
    
    cell1_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*2, WINDOW_HEIGHT - BUTTON_HEIGHT))
    
    cell1_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "1")
    
    
    cell2_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*2, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*3, WINDOW_HEIGHT - BUTTON_HEIGHT))
    
    cell2_label = graphics.Text(graphics.Point(BUTTON_WIDTH*2.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "2")
    

    cell3_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*3, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*4, WINDOW_HEIGHT - BUTTON_HEIGHT))

    cell3_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "3")
    
    
    cell4_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*1, BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*2, BUTTON_HEIGHT*3))

    cell4_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*2.5), 
                                   "4")
    
    
    cell5_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*2, BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*3, BUTTON_HEIGHT*3))

    cell5_label = graphics.Text(graphics.Point(BUTTON_WIDTH*2.5, WINDOW_HEIGHT - BUTTON_HEIGHT*2.5), 
                                   "5")
    
    
    cell6_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*3, BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*4, BUTTON_HEIGHT*3))

    cell6_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, WINDOW_HEIGHT - BUTTON_HEIGHT*2.5), 
                                   "6")
    

    cell7_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH, BUTTON_HEIGHT), 
                                    graphics.Point(BUTTON_WIDTH*2, BUTTON_HEIGHT*2))

    cell7_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, BUTTON_HEIGHT*1.5), 
                                   "7")
    
    
    cell8_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*2, BUTTON_HEIGHT), 
                                    graphics.Point(BUTTON_WIDTH*3, BUTTON_HEIGHT*2))

    cell8_label = graphics.Text(graphics.Point(BUTTON_WIDTH*2.5, BUTTON_HEIGHT*1.5), 
                                   "8")
    

    cell9_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*3, BUTTON_HEIGHT), 
                                    graphics.Point(BUTTON_WIDTH*4, BUTTON_HEIGHT*2))

    cell9_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, BUTTON_HEIGHT*1.5), 
                                   "9")
    
    # Build the top_menu_elements dictionary of (element_name, element_object) pairs
    grid_elements = dict( [ ("grid title", grid_label),
                               ("cell1_button", cell1_button) , 
                               ("cell1_label", cell1_label),
                               ("cell2_button", cell2_button) , 
                               ("cell2_label", cell2_label),
                               ("cell3_button", cell3_button) , 
                               ("cell3_label", cell3_label),
                               ("cell4_button", cell4_button) , 
                               ("cell4_label", cell4_label),
                               ("cell5_button", cell5_button) , 
                               ("cell5_label", cell5_label),
                               ("cell6_button", cell6_button) , 
                               ("cell6_label", cell6_label),
                               ("cell7_button", cell7_button) , 
                               ("cell7_label", cell7_label),
                               ("cell8_button", cell8_button) , 
                               ("cell8_label", cell8_label),
                               ("cell9_button", cell9_button) , 
                               ("cell9_label", cell9_label),
                               ] 
                             )
    

def init_end_menu():
    """ Initializes the difficulty menu elements
    
    Note the planned locations with respect to the globals: WINDOW_WIDTH, WINDOW_HEIGHT
    
    END_MENU Configuration:

    <----- WINDOW_WIDTH ----->
     -----------------------------   ^           BUTTON_WIDTH
    |         END MENU LABEL      |  |             <---->
    |      -----*      -----@     |  |              -----  ^       
    |     |  1  |     |  2  |     |  |             |     | | BUTTON_HEIGHT   
    |     +-----      o-----      |  |              -----  v   
    |                             | WINDOW_HEIGHT 
    |                             |  |
    |                             |  |
    |                             |  |
    |                             |  |
     -----------------------------   v
    0,0

    
    """
    global end_menu_elements
    # button_width = WINDOW_WIDTH/5
    # BUTTON_HEIGHT = WINDOW_HEIGHT/5
    
    # placed cntered at letter "E" of "END MENU LABEL"
    end_menu_label = graphics.Text(graphics.Point(WINDOW_WIDTH/2,WINDOW_HEIGHT-BUTTON_HEIGHT/2), 
                                   "END MENU")
    
    # see locations marked by "+" (lower left) and "*"(top right)
    continue_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*2, WINDOW_HEIGHT - BUTTON_HEIGHT))
    # placed cntered at button 1 of the top menu
    continue_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "Continue Playing")
    
    # see locations marked by "o" (lower left) and "@"(top right)
    main_button = graphics.Rectangle(graphics.Point(BUTTON_WIDTH*3, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                    graphics.Point(BUTTON_WIDTH*4, WINDOW_HEIGHT - BUTTON_HEIGHT))
    # placed cntered at button 2 of the top menu
    main_label = graphics.Text(graphics.Point(BUTTON_WIDTH*3.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "Main Menu")
    
    # Build the top_menu_elements dictionary of (element_name, element_object) pairs
    end_menu_elements = dict( [ ("end menu title", end_menu_label),
                               ("continue_button", continue_button) , 
                               ("continue_label", continue_label),
                               ("main_button", main_button),  
                               ("main_label", main_label)
                               ] 
                             )


def init_high_scores():
    """ Initializes the high_scores elements
    
    Note the planned locations with respect to the globals: WINDOW_WIDTH, WINDOW_HEIGHT
    
    GRID Configuration:

        <----- WINDOW_WIDTH ----->
     -----------------------------   ^           BUTTON_WIDTH
    |      HIGH SCORES LABEL      |  |             <---->
    |      name1, score1          |  |              ----  ^       
    |      name2, score2          |  |             |    | | BUTTON_HEIGHT   
    |      .                      |  |              ----  v   
    |      .                      | WINDOW_HEIGHT 
    |      .                      |  |
    |      name9, score9          |  |
    |      name10, score10        |  |
    |                             |  |
     -----------------------------   v
    0,0
    
    """
    global high_scores_elements
    
    # placed cntered at letter "R" of "HIGH SCORES LABEL"
    high_scores_label = graphics.Text(graphics.Point(WINDOW_WIDTH/2,WINDOW_HEIGHT-BUTTON_HEIGHT/4), 
                                   "HIGH SCORES")
    
    instructions_label = graphics.Text(graphics.Point(WINDOW_WIDTH/2,WINDOW_HEIGHT - BUTTON_HEIGHT*0.5), 
                                   "click anywhere to continue")
    
    
    cell0_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1), 
                                   "")
    
    
    cell1_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.25), 
                                   "")
    

    cell2_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.5), 
                                   "")
    

    cell3_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*1.75), 
                                   "")
    

    cell4_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*2), 
                                   "")


    cell5_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*2.25), 
                                   "")
    

    cell6_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*2.5), 
                                   "")
    
    
    cell7_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*2.75), 
                                   "")
    

    cell8_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*3), 
                                   "")
    
    
    cell9_label = graphics.Text(graphics.Point(BUTTON_WIDTH*1.5, WINDOW_HEIGHT - BUTTON_HEIGHT*3.25), 
                                   "")
    
    # Build the top_menu_elements dictionary of (element_name, element_object) pairs
    high_scores_elements = dict( [ ("high scores title", high_scores_label),
                                  ("instructions", instructions_label),
                                  ("cell0_label", cell0_label),
                                  ("cell1_label", cell1_label),
                                  ("cell2_label", cell2_label),
                                  ("cell3_label", cell3_label),
                                  ("cell4_label", cell4_label),
                                  ("cell5_label", cell5_label),
                                  ("cell6_label", cell6_label),
                                  ("cell7_label", cell7_label),
                                  ("cell8_label", cell8_label),
                                  ("cell9_label", cell9_label)                               
                                  ] 
                                )
    






# ----------------------------------------------------------------------------
#  FUNCTIONS FOR: DRAWING/UNDRAWING SCREENS
# ----------------------------------------------------------------------------

def draw_top_menu_screen():
    for elem_name, elem in top_menu_elements.items():
        elem.draw(window)

def undraw_top_menu():
    """ Calls undraw for all top menu elements """
    for elem_name, elem in top_menu_elements.items():
        elem.undraw()


def draw_name_input_screen_player1():
    for elem_name, elem in name_input_elements.items():
        if "1" in elem_name or "title" in elem_name: 
            elem.draw(window)


def undraw_name_input_screen_player1():
    for elem_name, elem in name_input_elements.items():
        if "1" in elem_name or "title" in elem_name: 
            elem.undraw()
            
def draw_name_input_screen_player2():
    for elem_name, elem in name_input_elements.items():
        if "2" in elem_name: # or "title" in elem_name: 
            elem.draw(window)


def undraw_name_input_screen_player2():
    for elem_name, elem in name_input_elements.items():
        if "2" in elem_name: # or "title" in elem_name: 
            elem.undraw()            


def draw_diff_menu_screen():
    for elem_name, elem in diff_menu_elements.items():
        elem.draw(window)

def undraw_diff_menu():
    """ Calls undraw for all difficulty menu elements """
    for elem_name, elem in diff_menu_elements.items():
        elem.undraw()

def draw_grid_screen():
    for elem_name, elem in grid_elements.items():
        elem.draw(window)

def undraw_grid():
    """ Calls undraw for all gridelements """
    for elem_name, elem in grid_elements.items():
        elem.undraw()


def draw_end_menu_screen():
    for elem_name, elem in end_menu_elements.items():
        elem.draw(window)

def undraw_end_menu():
    """ Calls undraw for all difficulty menu elements """
    for elem_name, elem in end_menu_elements.items():
        elem.undraw()

def draw_high_scores_screen():
    for elem_name, elem in high_scores_elements.items():
        elem.draw(window)
        
def undraw_high_scores():
    for elem_name, elem in high_scores_elements.items():
        elem.undraw()
    

# OLD console print (good for debugging)
def print_board(grid, turn_count):
    """ Prints the 3 by 3 board (3 prints, 3 variables per line) """
    print("Board:")
    for i in range( len(grid) ):
        for j in range( len(grid[0]) ): #assumes square grid with >0 elements 
            if turn_count == 0:
                # (3*i + j) converts grid index to linear number
                print(f" {(3*i + j + 1):3d} ", end="")
            else:
                print(f" {grid[i][j]:3s} ", end="")
            if j < 2:
                print("|", end="")
        print() # new line to go to next line
        if i < 2:
            print("-----|-----|-----")
    print()

    
    
def draw_grid(grid, turn_count):
    """ Draws the 3 by 3 board (using graphics) 
    
        It makes sure all top and difficulty elements are not shown
        and then it redraws the graphics element for the ttt board
    """
    if turn_count == 0:
        draw_grid_screen()


    for i in range( len(grid) ):
        for j in range( len(grid[0]) ): #assumes square grid with >0 elements 
            if turn_count == 0:
                # (3*i + j) converts grid index to linear number
                print(f" {(3*i + j + 1):3d} ", end="")
            else:
                print(f" {grid[i][j]:3s} ", end="")
            if j < 2:
                print("|", end="")
        print() # new line to go to next line
        if i < 2:
            print("-----|-----|-----")



def draw_cross(cell_number):
    """ draws a cross at the correct cell
    
    draws a cross and moves it to the center of the indicated cell number
    
    cross composed of poly_a and poly_b
    poly_a has pnt_a1, pnt_a2, pnt_a3, pnt_a4 
    poly_b has pnt_b1, pnt_b2, pnt_b3, pnt_b4 
    it looks like so:
        
            a2          b2      ^
           /  \       /   \     |
        a1      \   /      b3   |
           \      /      /      |
             \  /   \  /        |
              /\ 0,0 /\      cross_height
            /    \ /    \       |
          /      / \      \     |
        b1     /     \      a3  |       ^
          \  /         \   /    |       | cross_height/4
            b4          a4      v       v
    
        <-----cross_width---->
        <--->
        cross_width/4
        
    the whole cross is slightly smaller than the size of a button so 
    a1 is at -cross_width/2, cross_height/4
    a2 is at -cross_width/4, cross_height/2
    a3 is at cross_width/2, -cross_height/4
    a4 is at cross_width/4, -cross_height/2
    
    
    b1 is at -cross_width/2, -cross_height/4
    b2 is at cross_width/4, cross_height/2
    b3 is at cross_width/2, cross_height/4
    b4 is at -cross_width/4, -cross_height/2
    
    cell.x, cell.y are obtained from the cell_number
    In the end, the shape is moved to locaiton cell.x, cell.y
        
    """
    global shapes_elements
    cross_width = WINDOW_WIDTH/6
    cross_height = WINDOW_HEIGHT/6
    # print("TODO: DRAW cross at point x, y linked to cell_number")
    # print("TODO: Add cross to set of \"drawn move elements\" ")
    a1= graphics.Point( -cross_width/2,  cross_height/4 )
    a2= graphics.Point( -cross_width/4,  cross_height/2 )
    a3= graphics.Point(  cross_width/2, -cross_height/4 )
    a4= graphics.Point(  cross_width/4, -cross_height/2 )
    b1= graphics.Point( -cross_width/2, -cross_height/4 )
    b2= graphics.Point(  cross_width/4,  cross_height/2 )
    b3= graphics.Point(  cross_width/2,  cross_height/4 )
    b4= graphics.Point( -cross_width/4, -cross_height/2 )
    poly1 = graphics.Polygon( a1, a2, a3, a4 )
    poly2 = graphics.Polygon( b1, b2, b3, b4 )
    poly1.setFill("red")
    poly2.setFill("red")
    poly2.setOutline("red")

    # move the cross to central location of the cell label
    label_name = f"cell{cell_number}_label"
    cell_label = grid_elements[label_name]
    cell_point = cell_label.getAnchor()
    poly1.move(cell_point.x, cell_point.y)
    poly2.move(cell_point.x, cell_point.y)
    shapes_elements[f"poly1_{cell_number}"] = poly1
    shapes_elements[f"poly2_{cell_number}"] = poly2
    poly1.draw(window)
    poly2.draw(window)
    
    
    
    

def draw_circle(cell_number):
    """ draws a circle at the correct cell
    
    draws a circle and moves it to the center of the indicated cell number
    
    circle composed of circle_a and circle_b
    circle_a has pnt_a, and rad_a
    circle_b has pnt_b, and rad_b 
    it looks like so:
        
                 %%%%           
           %%%          %%%         ^
         %%                %%       |
       %         o  o         %     |  
              o        o            |
      %      o          o      %    |
      %      o   0, 0   o      % circ_height
              o        o            |
       %         o  o         %     |
         %%                %%       |       ^ 
           %%%          %%%         |       | circ_height/4
                 %%%%               v       v        
            
            rad_b: x--->  
            rad_a: x--------->
        <-----circ_width----->
                   <--->
                 circ_width/4
        
    the whole circle is slightly smaller than the size of a button so 
    pnt_a is at 0,0
    rad_a is cross_height/2
    pnt_b is at 0,0
    rad_b is cross_height/4
    
    
    cell.x, cell.y are obtained from the cell_number
    In the end, the shape is moved to locaiton cell.x, cell.y
        
    """
    global shapes_elements
    circle_width = WINDOW_WIDTH/6
    circle_height = WINDOW_HEIGHT/6
    
    # print("TODO: DRAW cross at point x, y linked to cell_number")
    # print("TODO: Add cross to set of \"drawn move elements\" ")
    pnt_a = graphics.Point(0,0)
    rad_a = circle_height/2
    pnt_b = graphics.Point(0,0)
    rad_b = circle_height/4
    circle_a = graphics.Circle(pnt_a, rad_a)
    circle_b = graphics.Circle(pnt_b, rad_b)
    
    circle_a.setFill("green")
    circle_b.setFill("white")

    # move the cross to central location of the cell label
    label_name = f"cell{cell_number}_label"
    cell_label = grid_elements[label_name]
    cell_point = cell_label.getAnchor()
    circle_a.move(cell_point.x, cell_point.y)
    circle_b.move(cell_point.x, cell_point.y)
    shapes_elements[f"circle_a_{cell_number}"] = circle_a
    shapes_elements[f"circle_b_{cell_number}"] = circle_b
    circle_a.draw(window)
    circle_b.draw(window)



def undraw_shapes_elements():
    for elem_name, elem in shapes_elements.items():
        elem.undraw()


def update_grid(next_pick, turn):
    if turn == 1:
        # draw a cross at location for next_pick
        draw_cross(next_pick)
    else:
        # draw a circle at location for next_pick
        draw_circle(next_pick)
        


# ----------------------------------------------------------------------------
#  FUNCTIONS FOR: CHECKING CLICKED ELEMENTS ON SCREEN
# ----------------------------------------------------------------------------

def check_inside_rectangle(rectangle, point):
    """ Is point inside rectangle? """

    # assume p1 is ll (lower left)
    ll = rectangle.getP1()  
    # assume p2 is ur (upper right)
    ur = rectangle.getP2() 
    # if point.x inside the x range and if point.y inside the y range: True
    return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()



def check_click_on_screen(screen_elements = {}):
    option_selected = ""
    
    # If empty element set, simply check for a click anywhere
    if not screen_elements:
        # wait until a user clicks somewhere
        clickpoint = window.getMouse()
        return ""
    
    # Wait for a button click
    # -----------------------
    while True:
        # wait until a user clicks somewhere
        clickpoint = window.getMouse()
        
        # check all buttons to see if any one of them was clicked
        for elem_name, elem in  screen_elements.items():
            if "button" in elem_name:
                button_clicked = check_inside_rectangle(elem, clickpoint)
                if button_clicked:
                    # save the name of clicked button
                    option_selected = elem_name
                    break
        # If no button was clicked, repeat "wait for button click"
        if option_selected == "":
            continue
        # otherwise go on to pick action
        break
    return option_selected

    
# Note: Removed input parameter (not needed anymore)
def get_input():
    """
    Get user input for either player, casts it to an integer, and returns it 
    
    First, we use a conditional to check te turn, 
        is to format the prompt
    
    Then, it runs a loop to make sure the input is correct.
        It gets the input  from the user and converts it to int, 
        If it is all digits and in the correct interval, it ends the loop 
        Otherwise, it prints a warning and lets the loop continue

    Parameters
    ----------
    turn : integer
        1 for player 1; 2 for player 2.

    Returns
    -------
    user_input : int
        a number in the range [1,9].

    """ 
    
    # Wait for a button click
    # -----------------------
    # does not return until a valid cell is clicked (even if occupied)
    option_selected = check_click_on_screen(grid_elements)
    return option_selected







# ----------------------------------------------------------------------------
#  FUNCTIONS FOR: INTERACTING WITH EACH SCREEN
# ----------------------------------------------------------------------------

def set_high_scores_labels(high_scores):
    """ Sets cell0_label to cell_9 label elements using the top 10 high scores"""
    for idx, key in enumerate(high_scores.keys()):
        score = high_scores[key]
        label_name = f"cell{idx}_label"
        label_element = high_scores_elements[label_name]
        label_element.setText(f"#{idx+1:2d}: {key:20s}...{score:3d}" )
        if idx >= 9:
            break
                            

    

def get_user_score(name, high_scores):
    """ gets a player record from the high_scores or creates a new one """
    score = high_scores.get(name, -1)
    if score == -1:
        print (f"There is no High-score for {name}")
        return [name, 0]
    else:
        print (f"The High-score for {name} is {score}")
        
    return [name, score]


def show_high_scores(high_scores):
    """ Very basic high-scores printer """
    print("\nHigh Scores")
    print(20*"-")
    for key in high_scores.keys():
        print(f"{key} : {high_scores[key]}")
    print()

    set_high_scores_labels(high_scores)
    draw_high_scores_screen()
    clickpoint = check_click_on_screen()
    undraw_high_scores()
    

def show_diff_menu_loop():
    """ Menu to get the difficulty level """
    
    
    # Hide the top menu options
    # --------------------------
    undraw_top_menu()
    
    while True:
        draw_diff_menu_screen()
    
        option_selected = ""
        
        # Wait for a button click
        # -----------------------
        option_selected = check_click_on_screen(diff_menu_elements)
        
        
        if option_selected == "quit_button":
            print ("Quitting. Bye-Bye!")
            return -1 # flag value to quit program
        else:
            print()
            if option_selected == "easy_button":
                return 1
            elif option_selected == "medium_button":
                return 2
            else:
                return 3




def show_end_menu_loop():
    """ Runs the loop to pick the action after each round of tic tac toe"""
    draw_end_menu_screen()
    option_selected = ""
    
    # Wait for a button click
    # -----------------------
    option_selected = check_click_on_screen(end_menu_elements)
    
    return option_selected
    
    

def show_top_menu_loop(high_scores):
    """
    Runs the top menu to obtain game state info
    
    The information returned includes the option picked,
    and the player information (names and scores)

    Parameters
    ----------
    high_scores : dictionary
        Name:score key:value pairs.

    Returns
    -------
    string
        option selected for gameplay.
    list with two pairs
        list with two (string, int) tuples for:
        [(player1_name, player1_record), (player2_name, player2_record)]
    int
        selected difficulty

    """
    
    while True:
        draw_top_menu_screen()
        
        option_selected = ""
        
        # Wait for a button click
        # -----------------------
        option_selected = check_click_on_screen(top_menu_elements)
    
        if option_selected == "quit_button":
            print ("Quitting. Bye-Bye!")
            player_info = []            
            window.close()            
            return "quit_button", player_info 
        if option_selected == "hs_button":
            undraw_top_menu()
            next_stepp = show_high_scores(high_scores)
            continue
        
        print()
        
        # Hide the top menu options
        # --------------------------
        undraw_top_menu()
    
        player1_entry = None
        player2_entry = None
        # read input: name for player 1 (Always needed for modes 1 and 2)
        draw_name_input_screen_player1()
        while True:            
            player1_entry = name_input_elements["p1_entry"]
            window.getMouse()
            player1_name = player1_entry.getText()
            # player1_name = input("Player 1: What's your name (single word please)? ")
            if " " not in player1_name and player1_name.isalpha():
                name1_ok = True                
                break
            player1_entry.setText("")
            print ("Please add no spaces, numbers or symbols")
        
        print()
        
        # get player1_record
        player1_record = get_user_score(player1_name, high_scores)
            
        if option_selected == "pvp_button":
            draw_name_input_screen_player2()
            # read input: name for player 2
            while True:
                player2_entry = name_input_elements["p2_entry"]
                window.getMouse()
                player2_name = player2_entry.getText()
                # player2_name = input("Player 2: What's your name (single word please)? ")
                if " " not in player2_name and player2_name.isalpha():
                    name2_ok = True
                    player2_entry.setText("")
                    undraw_name_input_screen_player2()
                    break
                player2_entry.setText("")
                print ("Please add no spaces, numbers or symbols")
                
        player1_entry.setText("")
        undraw_name_input_screen_player1()
        
        if option_selected == "pvc_button":
            
            player2_name = "Computer"
            
            # get difficulty
            difficulty = show_diff_menu_loop() 
            
            # example of how to read a flag value for "quitting"
            if difficulty == -1:
                return "quit_button", player_info, difficulty
            
            # Hide the top menu options
            # --------------------------
            undraw_diff_menu()

            
        # read file: history of wins vs losses per player
        # get player1_record
        player2_record = get_user_score(player2_name, high_scores)
        
        player_info = [(player1_name, player1_record), (player2_name, player2_record)]
        # Exit the top menu
        return option_selected, player_info, difficulty