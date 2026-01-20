"""
Created on Thu Apr  4 12:35:57 2024

@author: pablofrankbolton
"""

import mod_graph
import mod_utility
import time
import random


def app_loop(filename):
    """ Runs the game loop using graphics and dealing with user input """

    # example input from user (console)
    name = input("Your Name: ")

    # gets scores for possible updating
    score_dict = mod_utility.get_file_info(filename)

    # Debug print (to be removed at deployment)
    # mod_utility.print_dictionary (score_dict)

    # setup variables
    score = 0
    old_player = False

    # optionally react to inputs
    if name in score_dict.keys():
        print(f"{name}, try and beat your score: {score_dict [name]}")
        old_player = True


    # initializes the canvass window for the graphics
    win = mod_graph.initialize_window()

    pump_rad = 50
    circ, right, left, smile = mod_graph.make_pumpkin(150,150,pump_rad,win)
    mod_graph.draw_pumpkin(circ, right, left, smile, win)

    # creates a red circle1 at a point pnt1, with a radius rad1
    rad1 = 10
    circle1 = mod_graph.make_circle(20,20,rad1,"red")
    quit_point = circle1.getCenter()

    # indicates where to draw the red circle
    circle1.draw(win)

    # prep time label
    label = mod_graph.make_label(250, 20)
    label.draw(win)
    
    #p  prepares timing 
    secs = 0
    last_time = time.perf_counter()

    # APP LOOP (with Graphics)
    # ---------

    # basic intereactive program
    is_near_exit = False
    # repeats until clickpoint is inside the red circle
    while (not is_near_exit):
        # 1) get a mouse click point
        # click_point = win.getMouse() # waits until there is a click
        click_point = win.checkMouse() # gets mouse position but keeps going
        if click_point != None:  # in case we want to use checkMouse() later
            print(f"{name} clicked on: {click_point}")
            # 2) obtains two booleans:
            #    2.a) if the x coord of the click is near the red circle center x
            near_x_pumpkin = abs(click_point.x - circ.getCenter().x) < pump_rad
            #    2.b) if the y coord of the click is near the red circle center y
            near_y_pumpkin = abs(click_point.y - circ.getCenter().y) < pump_rad
            # 3) if both booleans are true, we clicked inside
            if near_x_pumpkin and near_y_pumpkin:
                #    3.a) undraw all pumpkin parts
                mod_graph.undraw_pumpkin(circ, right, left, smile)
                #    3.b) move all pumpkin parts
                # determine a random motion in x and y (max 50 units)
                dx = random.randint(-50,50) 
                dy = random.randint(-50,50)
                pump_pnt_x = circ.getCenter().getX()
                pump_pnt_y = circ.getCenter().getY()
                width_error = pump_pnt_x < 0 or pump_pnt_x > mod_graph.WIDTH
                height_error= pump_pnt_y < 0 or pump_pnt_y > mod_graph.HEIGHT
                if width_error or height_error:
                    circ, right, left, smile = mod_graph.reset_pumpkin(win,pump_rad)
                else:
                    print (f"Motion: dx: {dx}, dy: {dy}")
                    mod_graph.move_pumpkin(circ, right, left, smile,dx,dy)
                #    3.c) draw all pumpkin parts in win
                mod_graph.draw_pumpkin(circ, right, left, smile, win)
                # make other updates
                score += 5
            elif near_x_pumpkin:
                print("near x only")
                score += 1
            elif near_y_pumpkin:
                print("near y only")
                score += 2
            else:
                print("FAR")
                score -=5
    
            # Optional outputs (you might want to show this in graphics)
            print (f"{name} has {score} points")
    
            # 4) check if click point is inside the red circle
            near_x_exit = abs(click_point.x - quit_point.x) < rad1
            near_y_exit = abs(click_point.y - quit_point.y) < rad1
            is_near_exit = near_x_exit and near_y_exit
        else:
            # These actions could happen even though the user has not clicked
            next_time = time.perf_counter()
            if next_time - last_time > 1:
                secs += 1
                label.setText(f"{secs}")
                last_time = next_time
            

    # Do some "After Loop" actions
    mod_utility.write_to_file(filename, score_dict, name, score, old_player)

    print("You clicked the red point!")
    win.close()

# ### Clean VERSION
# def app_loop(filename):
#     """ Runs the game loop using graphics and dealing with user input """
# pass # performs appropriate actions \