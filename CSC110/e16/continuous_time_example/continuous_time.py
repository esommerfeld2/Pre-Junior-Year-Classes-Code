#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Nov 16 10:43:38 2024

@author: pfrank
"""

import graphics
import time

# window where everything will get drawn
win = None
# Window width
WIDTH = 300
# Window height
HEIGHT = 200

# horizon height
HORIZON = 50
# character total height
CHAR_HEIGHT = 50
# character total width
CHAR_WIDTH = 50
# how much to move the character to the right
CHAR_OFFSET = 50  
# character central point (half it's height above the horizon)
CHAR_POINT = graphics.Point(CHAR_OFFSET, HORIZON + CHAR_HEIGHT/2)    
# list to keep hardcoded movement sequence (relative to CHAR_POINT)
char_movement = []
# dictionary to store every graphics object
graphcs_elements = {}
# Time limit
TIME_LIMIT = 10
# how often to change the timer
TIME_UNIT = 1
# how much time should pass between character movement steps
CHAR_MOTION_TIME = TIME_UNIT/10

# Graphics Object makers
# ===========================
def initialize_window():
    """ Simply initializes the win global window variable for graphics """
    global win
    # creates the canvass window for the graphics
    win = graphics.GraphWin("My Window",WIDTH,HEIGHT)
    # Sets the coordinate system
    win.setCoords(0,0, WIDTH, HEIGHT)

    # changes the background color
    win.setBackground(graphics.color_rgb(153, 217, 240))



def make_char():
    """ Makes the character from an image (png with transparency """
    global graphcs_elements
    char = graphics.Image(CHAR_POINT, "stick-figure-transparent-small.png")
    graphcs_elements["char"] = char
    
    
def init_movements():
    """ Hardcoded 8 step jump dx and dy as point pairs """
    global char_movement
    height_change = 0
    pt = graphics.Point(0, height_change)
    char_movement.append(pt)
    
    height_change = 20
    pt = graphics.Point(0, height_change)
    char_movement.append(pt)
    
    height_change = 10
    pt = graphics.Point(0, height_change)
    char_movement.append(pt)
    
    height_change = 5
    pt = graphics.Point(0, height_change)
    char_movement.append(pt)
    
    height_change = 0
    pt = graphics.Point(0, height_change)
    char_movement.append(pt)
    
    height_change = -5
    pt = graphics.Point(0, height_change)
    char_movement.append(pt)
    
    height_change = -10
    pt = graphics.Point(0, height_change)
    char_movement.append(pt)
    
    height_change = -20
    pt = graphics.Point(0, height_change)
    char_movement.append(pt)


    
def make_timer():
    """ Makes the timer label """
    global graphcs_elements
    timer = graphics.Text(graphics.Point(WIDTH - CHAR_OFFSET, CHAR_HEIGHT*2), "0")
    timer.setSize(20)
    graphcs_elements["timer"] = timer
    
def make_fixed_scene():
    """ Makes the ground, timer, and stop button """
    global graphcs_elements
    ground = graphics.Rectangle(graphics.Point(-1,-1), 
                              graphics.Point(WIDTH + 1,HORIZON)) 
    ground.setFill(graphics.color_rgb(44, 112, 46))
    
    stop_center = graphics.Point(WIDTH - CHAR_OFFSET, 0 + HORIZON - HORIZON/2)
    stop_pa = graphics.Point(WIDTH - CHAR_OFFSET*1.5, 5)
    stop_pb = graphics.Point(WIDTH - CHAR_OFFSET*0.5, HORIZON*0.9)
    stop = graphics.Rectangle(stop_pa, stop_pb) 
    stop.setFill("red")
    stop_text = graphics.Text(stop_center, "STOP")
    stop_text.setSize(16)
    
    graphcs_elements["ground"] = ground
    graphcs_elements["stop"] = stop
    graphcs_elements["stop_text"] = stop_text

def draw_object(name):
    """ generic draw function """
    obj = graphcs_elements[name]
    obj.draw(win)
    
def undraw_object(name):
    """ generic undraw function """
    obj = graphcs_elements[name]
    obj.undraw()

def move_object(name, dx, dy):
    """ generic move function """
    obj = graphcs_elements[name]
    obj.move(dx, dy)
    
def draw_all(element_dictionary):
    """ draws all elements given a dictionary of elements """
    for elem in element_dictionary.values():
        elem.draw(win)
        
def undraw_all():
    for elem in graphcs_elements.values():
        elem.undraw()        

def check_click_in_rectangle(point, rect):
    pa = rect.getP1()
    pb = rect.getP2()
    inside_x = point.getX() > pa.getX() and point.getX() < pb.getX()
    inside_y = point.getY() > pa.getY() and point.getY() < pb.getY()
    if inside_x and inside_y:
        return True
    return False
    

def main():
    # initializes the canvass window and all graphics elements
    initialize_window()
    make_fixed_scene()
    make_char()
    init_movements()
    make_timer()
    
    # draws all elements
    draw_all(graphcs_elements)
    
    #p  prepares timing 
    secs = 0
    start_time = time.perf_counter()

    # creating a rectangle over the char image to chack "clicks"
    char_center_x = CHAR_POINT.getX()
    char_center_y= CHAR_POINT.getY()
    pa = graphics.Point(char_center_x - CHAR_WIDTH/2, char_center_y - CHAR_HEIGHT/2)
    pb = graphics.Point(char_center_x + CHAR_WIDTH/2, char_center_y + CHAR_HEIGHT/2)
    
    # a rectangle around the char, in case another click option is added
    char_rect = graphics.Rectangle(pa, pb)
    
    timer = graphcs_elements["timer"]
    stop = graphcs_elements["stop"]
    
    # initializes counters for interval and char motion
    interval = 0
    movement_count = 0
    moving = False
    char_motion_time = 0
    last_motion_time = 0
    
    # repeats until clickpoint is inside the red rectangle or 10 secs have passed
    while True:
        # These actions could happen even though the user has not clicked
        next_time = time.perf_counter()
        interval = next_time - start_time        
        
        if interval > TIME_UNIT:
            # update timer after 1 TIME_UNIT
            secs += TIME_UNIT
            interval = 0
            timer.setText(f"{secs}")
            start_time = next_time
            
            
        
        if secs > TIME_LIMIT:
            # end the game if limit reached
            print(f"ENDING GAME AFTER {TIME_LIMIT} seconds")
            break
        
        # 1) get a mouse click point
        # click_point = win.getMouse() # waits until there is a click
        click_point = win.checkMouse() # gets mouse position but keeps going
        key_pressed = win.checkKey()
        
        # check for click
        if click_point != None:  # in case we want to use checkMouse() later
            print(f"clicked on: {click_point}")
            on_stop = check_click_in_rectangle(click_point, stop)
            # reset, since click was detected
            click_point = None  
            if on_stop:
                # check if click on the stop button
                print("clicked inside STOP")
                break
        
        # check if key pressed
        if key_pressed != "":
            print (f"Pressed Key: {key_pressed}")
            # record start of motion time
            last_motion_time = time.perf_counter()
            # reset, since key press was detected 
            key_pressed = None
            moving = True
        
        # get time interval since last motion was completed
        # NOTE this is different than a full time interval
        # this allows actions to happen at different speeds
        char_motion_time = next_time - last_motion_time

        # check if another motion step needs to be done
        if moving and char_motion_time > CHAR_MOTION_TIME:
            # reset last_motion time
            last_motion_time = next_time
            # move all char parts
            #   1. get motion as a Point: dx, dy
            motion_as_point = char_movement[movement_count]
            #   2. get dx, dy from the movement
            dx = motion_as_point.getX()
            dy = motion_as_point.getY()
            move_object("char", dx, dy)
            # increase movement count
            movement_count += 1
            if movement_count >= len(char_movement):
                # stop movement when done
                moving = False
                movement_count = 0
       
      

    # Do some "After Loop" actions
    print("Done with main loop")
    win.close()
    
    
if __name__ == "__main__":
    main()