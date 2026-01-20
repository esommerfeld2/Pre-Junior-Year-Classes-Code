#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 19 22:41:57 2024

@author: fidafathimabijin
"""

import jzgraphics

win= ""

def main_screen(highscorenum):

    """Loads the main screen, initializes the game window, and shows instructions and a start button."""
    
    # Initialize the game window
    global win
    win = jzgraphics.GraphWin("Main Screen", 600, 400)
    win.setBackground("thistle")
    
    # Title Text
    title = jzgraphics.Text(jzgraphics.Point(300, 50), "Bunny's Garden")
    title.setSize(25)
    title.setFace("helvetica")
    title.setTextColor("black")
    title.setStyle("bold italic")
    title.setFill("mediumpurple")
    title.draw(win)
    
    # Instructions
    instructions = jzgraphics.Text(jzgraphics.Point(300, 150), "How to Play:\n Press UP to jump over bushes.\n Press DOWN to duck under rocks.\nTry to survive as long as possible!")
    instructions.setSize(15)
    instructions.setFace("helvetica")
    instructions.draw(win)
    
    #Draws the High Score on the screen
    high_score = jzgraphics.Text(jzgraphics.Point(287, 250), "High Score: ")
    high_score.setSize(15)
    high_score.setFace("helvetica")
    high_score.draw(win)
    high_score = jzgraphics.Text(jzgraphics.Point(338, 250), highscorenum)
    high_score.setSize(15)
    high_score.setFace("helvetica")
    high_score.draw(win)
    
    # Draw Start Button
    start_button = buttons(win)
    
    # Wait for user interaction
    while True:
        click_point = win.getMouse()
        if check_button_click(click_point, start_button):
            # Clear the screen and exit to start the game
            win.close()
            return

def buttons(win):
    
    """Creates a "Start Game" button"""

    # the rectangle for button
    button_rect = jzgraphics.Rectangle(jzgraphics.Point(250, 300), jzgraphics.Point(350, 350))
    button_rect.setFill("mediumpurple")
    button_rect.setOutline("black")
    button_rect.draw(win)
    
    # text for button
    button_text = jzgraphics.Text(jzgraphics.Point(300, 325), "Start Game")
    button_text.setSize(14)
    button_text.setStyle("bold")
    button_text.setTextColor("white")
    button_text.draw(win)
    
    return button_rect
    
def check_button_click(point, button):
 
    #Checks if a button is clicked

    # Get button coordinates
    button_p1 = button.getP1()
    button_p2 = button.getP2()
    return button_p1.getX() < point.getX() < button_p2.getX() and button_p1.getY() < point.getY() < button_p2.getY()
def main():

    """Main function initializes the game."""
    
    main_screen(0)

if __name__ == "__main__":
    main()
