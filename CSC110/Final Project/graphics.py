"""
Graphics Module
Runs all graphics for the game
"""

import jzgraphics
import time
import random

###############################################################################
# Global varraibles setting up the window

# Window 1
# Creates the canvas window for the graphics
win = ""

# Creates the baseline
pnt0a = jzgraphics.Point(0, 75)
pnt0b = jzgraphics.Point(300, 75)
baseline = jzgraphics.Line(pnt0a, pnt0b)

# This is the intial background lines, there are 15 lines
# Each line has a length of 2,5,or 10 and a height at 66,68, or 70
# first chunk 0-30
littledash1 = jzgraphics.Line(
    jzgraphics.Point(0, 70), jzgraphics.Point(10, 70)
)
littledash2 = jzgraphics.Line(
    jzgraphics.Point(20, 68), jzgraphics.Point(22, 68)
)
# second chunk 30-60
littledash3 = jzgraphics.Line(
    jzgraphics.Point(45, 70), jzgraphics.Point(50, 70)
)
# third chunk 60-90
littledash4 = jzgraphics.Line(
    jzgraphics.Point(70, 68), jzgraphics.Point(80, 68)
)
# fouth chunk 90-120
littledash5 = jzgraphics.Line(
    jzgraphics.Point(95, 70), jzgraphics.Point(97, 70)
)
littledash6 = jzgraphics.Line(
    jzgraphics.Point(110, 66), jzgraphics.Point(120, 66)
)
# fith chunk 120-150
littledash7 = jzgraphics.Line(
    jzgraphics.Point(125, 70), jzgraphics.Point(127, 70)
)
littledash8 = jzgraphics.Line(
    jzgraphics.Point(135, 68), jzgraphics.Point(140, 68)
)
# sixth chunk 150-180
littledash9 = jzgraphics.Line(
    jzgraphics.Point(160, 66), jzgraphics.Point(162, 66)
)
# seventh chunk 180-210
littledash10 = jzgraphics.Line(
    jzgraphics.Point(180, 70), jzgraphics.Point(185, 70)
)
littledash11 = jzgraphics.Line(
    jzgraphics.Point(190, 68), jzgraphics.Point(200, 68)
)
# eigth chunk 210-240
littledash12 = jzgraphics.Line(
    jzgraphics.Point(220, 70), jzgraphics.Point(225, 70)
)
# ninth chunk 240-270
littledash13 = jzgraphics.Line(
    jzgraphics.Point(245, 66), jzgraphics.Point(250, 66)
)
littledash14 = jzgraphics.Line(
    jzgraphics.Point(260, 68), jzgraphics.Point(270, 68)
)
# tenth chunk 270-300
littledash15 = jzgraphics.Line(
    jzgraphics.Point(290, 66), jzgraphics.Point(292, 66)
)

# lists used to itterate through backgrounds
littledashlist1 = [littledash1, littledash2]
littledashlist2 = [littledash3]
littledashlist3 = [littledash4]
littledashlist4 = [littledash5, littledash6]
littledashlist5 = [littledash7, littledash8]
littledashlist6 = [littledash9]
littledashlist7 = [littledash10, littledash11]
littledashlist8 = [littledash12]
littledashlist9 = [littledash13, littledash14]
littledashlist10 = [littledash15]

# lists for c, also used to itterate through backgrounds (they are labeled c because at one point I also had b but then relaized that I didn't need a b)
littledashlistlc = []
littledashlist2c = []
littledashlist3c = []
littledashlist4c = []
littledashlist5c = []
littledashlist6c = []
littledashlist7c = []
littledashlist8c = []
littledashlist9c = []
littledashlist10c = []

# main list, used to load current backgrounds
littledashlistin = [
    littledash1,
    littledash2,
    littledash3,
    littledash4,
    littledash5,
    littledash6,
    littledash7,
    littledash8,
    littledash9,
    littledash10,
    littledash11,
    littledash12,
    littledash13,
    littledash14,
    littledash15,
]

# Global Varraibles= objects on screen
# Draws the character bunny and a box around it
#The box is used later to see if the bunny has run into a bush or burrow
bunnyimage = jzgraphics.Image(jzgraphics.Point(100, 95), "CSbunny.png")
bunnybox = jzgraphics.Rectangle(
    jzgraphics.Point(90, 45), jzgraphics.Point(120, 105)
)

# Draws the object bush and a box around it
#The box is used later to see if the bunny has run into a bush or burrow
bushimage = jzgraphics.Image(jzgraphics.Point(285, 91), "bushex.png")
bushbox = jzgraphics.Rectangle(
    jzgraphics.Point(270, 45), jzgraphics.Point(300, 105)
)

# Draws the object burrow and a box around it
#The box is used later to see if the bunny has run into a bush or burrow
burrowimage = jzgraphics.Image(jzgraphics.Point(285, 120), "burrow.png")
burrowbox = jzgraphics.Rectangle(
    jzgraphics.Point(270, 105), jzgraphics.Point(300, 45)
)

# This tracks how many times we go through the loop
# Used when dertiming what backgrounds to load
loopnumber = 1

#Set up what obstacle is generated
num= 0
###############################################################################


def background_creater():
    """
    Creates the intial background
    Input: none
    Output: none
    """

    # loading the background
    for i in littledashlistin:
        i.draw(win)


def chunk1():
    """
    Creates a background chunk
    Input: none
    Output: bone
    """
    
    #Grabs the list
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    #if the loop number is greater than 2 the c chunk has already been drawn so it needs to undraw it first
    if loopnumber >= 2:
        global littledashlist1c
        for i in littledashlist1c:
            i.undraw()
            
    #resets the c lines so they aren't off screen
    littledash1c = jzgraphics.Line(
        jzgraphics.Point(270, 66), jzgraphics.Point(275, 66)
    )
    littledash2c = jzgraphics.Line(
        jzgraphics.Point(20, 68), jzgraphics.Point(22, 68)
    )
    littledashlist1c = [littledash1c, littledash2c]
    
    #draws the c lines back on screen
    for i in littledashlist1c:
        i.draw(win)
    littledashlistin = littledashlistin[2:]
    littledashlistin.append(littledash1c)
    littledashlistin.append(littledash2c)
    
    #if it is the first loop the intial background needs to be undrawn
    if loopnumber == 1:
        for i in littledashlist1:
            i.undraw()


def chunk2():
    """
    Creates a background chunk
    Input: none
    Output: none
    """
    
    #This is the same code as chunk 1 but just acts on different lines
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    if loopnumber >= 2:
        global littledashlist2c
        for i in littledashlist2c:
            i.undraw()
    littledash3c = jzgraphics.Line(
        jzgraphics.Point(290, 70), jzgraphics.Point(292, 70)
    )
    littledashlist2c = [littledash3c]
    for i in littledashlist2c:
        i.draw(win)
    littledashlistin = littledashlistin[1:]
    littledashlistin.append(littledash3c)
    if loopnumber == 1:
        for i in littledashlist2:
            i.undraw()


def chunk3():
    """
    Creates a background chunk
    Input: none
    Output: bone
    """
    
    #This is the same code as chunk 1 but just acts on different lines
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    if loopnumber >= 2:
        global littledashlist3c
        for i in littledashlist3c:
            i.undraw()
    littledash4c = jzgraphics.Line(
        jzgraphics.Point(275, 66), jzgraphics.Point(285, 66)
    )
    littledashlist3c = [littledash4c]
    for i in littledashlist3c:
        i.draw(win)
    littledashlistin = littledashlistin[1:]
    littledashlistin.append(littledash4c)
    if loopnumber == 1:
        for i in littledashlist3:
            i.undraw()


def chunk4():
    """
    Creates a background chunk
    Input: none
    Output: none
    """
    
    #This is the same code as chunk 1 but just acts on different lines
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    if loopnumber >= 2:
        global littledashlist4c
        for i in littledashlist4c:
            i.undraw()
    littledash5c = jzgraphics.Line(
        jzgraphics.Point(270, 68), jzgraphics.Point(275, 68)
    )
    littledash6c = jzgraphics.Line(
        jzgraphics.Point(290, 66), jzgraphics.Point(300, 66)
    )
    littledashlist4c = [littledash5c, littledash6c]
    for i in littledashlist4c:
        i.draw(win)
    littledashlistin = littledashlistin[2:]
    littledashlistin.append(littledash5c)
    littledashlistin.append(littledash6c)
    if loopnumber == 1:
        for i in littledashlist4:
            i.undraw()


def chunk5():
    """
    Creates a background chunk
    Input: none
    Output: none
    """
    
    #This is the same code as chunk 1 but just acts on different lines
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    if loopnumber >= 2:
        global littledashlist5c
        for i in littledashlist5c:
            i.undraw()
    littledash7c = jzgraphics.Line(
        jzgraphics.Point(275, 68), jzgraphics.Point(280, 68)
    )
    littledash8c = jzgraphics.Line(
        jzgraphics.Point(290, 66), jzgraphics.Point(292, 66)
    )
    littledashlist5c = [littledash7c, littledash8c]
    for i in littledashlist5c:
        i.draw(win)
    littledashlistin = littledashlistin[2:]
    littledashlistin.append(littledash7c)
    littledashlistin.append(littledash8c)
    if loopnumber == 1:
        for i in littledashlist5:
            i.undraw()


def chunk6():
    """
    Creates a background chunk
    Input: none
    Output: none
    """
    
    #This is the same code as chunk 1 but just acts on different lines
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    if loopnumber >= 2:
        global littledashlist6c
        for i in littledashlist6c:
            i.undraw()
    littledash9c = jzgraphics.Line(
        jzgraphics.Point(280, 70), jzgraphics.Point(285, 70)
    )
    littledashlist6c = [littledash9c]
    for i in littledashlist6c:
        i.draw(win)
    littledashlistin = littledashlistin[1:]
    littledashlistin.append(littledash9c)
    if loopnumber == 1:
        for i in littledashlist6:
            i.undraw()


def chunk7():
    """
    Creates a background chunk
    Input: none
    Output: none
    """
    
    #This is the same code as chunk 1 but just acts on different lines
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    if loopnumber >= 2:
        global littledashlist7c
        for i in littledashlist7c:
            i.undraw()
    littledash10c = jzgraphics.Line(
        jzgraphics.Point(280, 70), jzgraphics.Point(282, 70)
    )
    littledash11c = jzgraphics.Line(
        jzgraphics.Point(290, 68), jzgraphics.Point(300, 68)
    )
    littledashlist7c = [littledash10c, littledash11c]
    for i in littledashlist7c:
        i.draw(win)
    littledashlistin = littledashlistin[2:]
    littledashlistin.append(littledash10c)
    littledashlistin.append(littledash11c)
    if loopnumber == 1:
        for i in littledashlist7:
            i.undraw()


def chunk8():
    """
    Creates a background chunk
    Input: none
    Output: none
    """
    
    #This is the same code as chunk 1 but just acts on different lines
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    if loopnumber >= 2:
        global littledashlist8c
        for i in littledashlist8c:
            i.undraw()
    littledash12c = jzgraphics.Line(
        jzgraphics.Point(285, 66), jzgraphics.Point(290, 66)
    )
    littledashlist8c = [littledash12c]
    for i in littledashlist8c:
        i.draw(win)
    littledashlistin = littledashlistin[1:]
    littledashlistin.append(littledash12c)
    if loopnumber == 1:
        for i in littledashlist8:
            i.undraw()


def chunk9():
    """
    Creates a background chunk
    Input: none
    Output: none
    """
    
    #This is the same code as chunk 1 but just acts on different lines
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    if loopnumber >= 2:
        global littledashlist9c
        for i in littledashlist9c:
            i.undraw()
    littledash13c = jzgraphics.Line(
        jzgraphics.Point(280, 68), jzgraphics.Point(282, 68)
    )
    littledash14c = jzgraphics.Line(
        jzgraphics.Point(290, 70), jzgraphics.Point(300, 70)
    )
    littledashlist9c = [littledash13c, littledash14c]
    for i in littledashlist9c:
        i.draw(win)
    littledashlistin = littledashlistin[2:]
    littledashlistin.append(littledash13c)
    littledashlistin.append(littledash14c)
    if loopnumber == 1:
        for i in littledashlist9:
            i.undraw()


def chunk10():
    """
    Creates a background chunk
    Input: none
    Output: none
    """

    #This is the same code as chunk 1 but just acts on different lines
    global littledashlistin
    for i in littledashlistin:
        i.move(-30, 0)
    if loopnumber >= 2:
        global littledashlist10c
        for i in littledashlist10c:
            i.undraw()
    littledash15c = jzgraphics.Line(
        jzgraphics.Point(290, 68), jzgraphics.Point(295, 68)
    )
    littledashlist10c = [littledash15c]
    for i in littledashlist10c:
        i.draw(win)
    littledashlistin = littledashlistin[1:]
    littledashlistin.append(littledash15c)
    if loopnumber == 1:
        for i in littledashlist10:
            i.undraw()


###############################################################################


def bunny():
    """
    Loads the bunny onto the game screen
    Input: none
    Output: none
    """
    # draws bunny
    bunnyimage.draw(win)


def move_bush():
    """
    Moves bush over 30 points
    Input: none
    Output: none
    """
    #moves bush and bush box
    bushimage.move(-30, 0)
    bushbox.move(-30, 0)


def move_burrow():
    """
    Moves bush over 30 points
    Input: none
    Output: none
    """
    
    #moves burrow and burrow  box
    burrowimage.move(-30, 0)
    burrowbox.move(-30,0)

def rectangles_are_the_same(rectangle1, rectangle2):
    """
    Checks if two rectanlges have the same center point
    Input: two rectangles
    Output: returns True if the rectangles cetner points are the same
    """
    # Gets the center points then extracts the x and y cordinates for each rectanlge
    center1= rectangle1.getCenter()
    xcenter1 = center1.getX()
    ycenter1= center1.getY()
    center2= rectangle2.getCenter()
    xcenter2= center2.getX()
    ycenter2 = center2.getY()
    # Checks if the x cordinates match and if the y cordinates match
    if xcenter1 == xcenter2 and ycenter1 == ycenter2:
        return True

def arrow_clicked():
    """
    Checks if the up or down arrow was clicked
    Input: none
    Output: returns False if neither arrow was clicked and rectanlges_are_the_same() returns True
    """
    #checks if a key is clicked
    keystring = win.checkKey()
    
    #Checks what obstacle was generated
    global num
    #If the up arrow is clicked
    if keystring == "Up":
        global bunnyimage
        #Move the bunny up
        bunnyimage.move(0, 60)
        #Load the next chunks and move objects over
        chunk6()
        move_bush()
        move_burrow()
        #If the object is a burrow the bunny runs into it and the game stops
        if num == 2:
            time.sleep(1.5)
            bunnyimage.move(0, -60)
            return False
        #game conintues if the object was a bush or no object   
        chunk7()
        move_bush()
        move_burrow()
        #Move the bunny back down
        bunnyimage.move(0, -60)
    elif keystring == "Down":
        bunnyimage
        #Move the bunny down
        bunnyimage.move(0, -60)
        #Load the next chunks and move objects over
        chunk6()
        move_bush()
        move_burrow()
        #If the object is a bush the bunny runs into it and the game stops
        if num == 1:
            time.sleep(1.5)
            bunnyimage.move(0, 60)
            return False
        chunk7()
        move_bush()
        move_burrow()
        #Move the bunny back down
        bunnyimage.move(0, 60)
    else:
        #Moves the chunks over
        chunk6()
        move_bush()
        move_burrow()
        
        #Check to see if the bunny and bush are in the same area, meaning the player to press a key
        checkcrash= rectangles_are_the_same(bunnybox, bushbox)
        #If they are in the same area return False
        if checkcrash == True:
            time.sleep(1.5)
            return False
        #Check to see if the bunny and burrow are in the same area, meaning the player failed to press a key
        checkcrash2= rectangles_are_the_same(bunnybox, burrowbox)
        #If they are in the same are return False
        if checkcrash2 == True:
            time.sleep(1.5)
            return False
        #Load the last chunk
        chunk7()
        move_bush()
        move_burrow()


def game_loop():
    """
    Loads the game screen, displays background and bunny, moves background, generates random obstacles, stops game if the bunny runs into an obstacle
    Input: no input
    Output: final score (in seconds)
    """
    #Sets up windo
    global win
    win = jzgraphics.GraphWin("My Window", 600, 400)
    
    # Sets the coordinate system
    win.setCoords(0, 0, 300, 200)
    
    #Sets the background color
    win.setBackground("thistle")
    
    #Draw baseline
    baseline.draw(win)
    
    # Load intial background
    background_creater()

    # start timer
    secs = 0
    # Load the timer on the screen
    timer = jzgraphics.Text(jzgraphics.Point(275, 180), secs)
    timer.draw(win)
    last_time = time.perf_counter()

    # load characters
    bunny()

    # Start game!
    while True:
        
        #Generates random number
        
        global num
        num = random.randint(1,3)
        global loopnumber
        if loopnumber >= 15:
            num = random.randint(1,2)
        
        #A bush is generated
        if num == 1:
            global bushimage
            bushimage = jzgraphics.Image(
                jzgraphics.Point(270, 91), "bushex.png"
            )
            bushimage.draw(win)
            global bushbox
            bushbox = jzgraphics.Rectangle(
                jzgraphics.Point(270, 45), jzgraphics.Point(300, 105)
            )
            
            #Starts moving background and bush
            chunk1()
            move_bush()
            chunk2()
            move_bush()
            chunk3()
            move_bush()
            chunk4()
            move_bush()
            chunk5()
            move_bush()
            
            #Checks to see if the player avioded the bush
            madeit = arrow_clicked()
            #If they failed to avoid the bush they loose and the score is returned
            if madeit == False:
                win.close()
                return secs

            # This loads the rest of the chunks moving the bush off screen and then undrawing it
            chunk8()
            move_bush()
            chunk9()
            move_bush()
            chunk10()
            move_bush()
            bushimage.undraw()

        #This generates a burrow
        if num == 2:
            global burrowimage
            burrowimage = jzgraphics.Image(
                jzgraphics.Point(270, 120), "burrow.png"
            )
            burrowimage.draw(win)
            global burrowbox
            burrowbox = jzgraphics.Rectangle(
                jzgraphics.Point(270, 45), jzgraphics.Point(300, 105)
            )
            
            #Moves the background and the burrow
            chunk1()
            move_burrow()
            chunk2()
            move_burrow()
            chunk3()
            move_burrow()
            chunk4()
            move_burrow()
            chunk5()
            move_burrow()
            
            #Checks to see if the up or down arrow was pressed
            madeit= arrow_clicked()
            
            #If no arrow was pressed, return seconds
            if madeit == False:
                win.close()
                return secs

            # This loads the rest of the chunks moving the burrow off screen and then undrawing it
            chunk8()
            move_burrow()
            chunk9()
            move_burrow()
            chunk10()
            move_burrow()
            burrowimage.undraw()
            
        #Generates no obstacles and moves the background
        if num == 3:
            chunk1()
            chunk2()
            chunk3()
            chunk4()
            chunk5()
            chunk6()
            chunk7()
            chunk8()
            chunk9()
            chunk10()

        # Update the timer timer
        next_time = time.perf_counter()
        if next_time - last_time > 1:
            timer.undraw()
            secs += 1
            timer = jzgraphics.Text(jzgraphics.Point(275, 180), secs)
            timer.draw(win)
            last_time = next_time

        # Counting how many loops you go through
        loopnumber += 1


def main():
    """
Calls game_loop() and runs through the main game
Input: none
Output: none
    """
    game_loop()

if __name__ == "__main__":
    main()
