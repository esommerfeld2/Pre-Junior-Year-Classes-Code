"""
Drawing Module

Contains all graphics functions

Pablo Frank and Yak Imechi, 2024
"""

import graphics

WIDTH = 300
HEIGHT = 200

# Graphics Object makers
# ===========================
def initialize_window():
    # creates the canvass window for the graphics
    win = graphics.GraphWin("My Window",WIDTH,HEIGHT)
    # Sets the coordinate system
    win.setCoords(0,0, WIDTH, HEIGHT)

    # changes the background color
    win.setBackground(graphics.color_rgb(50,60,120))
    return win

def make_pumpkin_circle(x, y, r, win):
    """ basic function to make circle wrt the center x, y """
    circ = graphics.Circle(graphics.Point(x, y), r)
    circ.setFill("orange")
    return circ

def make_pumpkin_right_eye(x, y, r, win):
    """ basic function to make the right eye wrt the center """
    right_eye = graphics.Polygon(
        graphics.Point(x + r/4, y + r/8),
        graphics.Point(x + r/2, y + r/4),
        graphics.Point(x + r/2, y + r/2)
    )
    right_eye.setFill("black")
    return right_eye

def make_pumpkin_left_eye(x, y, r, win):
    """ basic function to make left eye wrt the center """
    left_eye = graphics.Polygon(
        graphics.Point(x - r/4, y + r/8),
        graphics.Point(x - r/2, y + r/4),
        graphics.Point(x - r/2, y + r/2)
    )
    left_eye.setFill("black")
    return left_eye

def make_pumpkin_smile(x, y, r, win):
    """basic function to make eye wrt the center """
    smile = graphics.Polygon(
        graphics.Point(x - 2*r/3, y),
        graphics.Point(x, y - r/4),
        graphics.Point(x + 2*r/3, y),
        graphics.Point(x + r/2, y - r/4),
        graphics.Point(x, y - r/2),
        graphics.Point(x - r/2, y - r/4),
    )
    smile.setFill("black")
    return smile

def make_pumpkin(x, y, r, win):
    """ main pumpkin maker

        function that calls the other functions to
        make and return a complex pumpkin
    """
    circ = make_pumpkin_circle(x, y, r, win)
    right = make_pumpkin_right_eye(x, y, r, win)
    left = make_pumpkin_left_eye(x, y, r, win)
    smile = make_pumpkin_smile(x, y, r, win)
    return circ, right, left, smile

def make_circle(xcoord, ycoord, rad, color):
    # creates a red circle1 at a point pnt1, with a radius rad1
    pnt1 = graphics.Point(xcoord,ycoord)
    rad1 = rad
    circle = graphics.Circle(pnt1, rad1)
    circle.setFill(color)
    return circle

def make_label(xcoord, ycoord):
    # creates a red circle1 at a point pnt1, with a radius rad1
    pnt1 = graphics.Point(xcoord,ycoord)
    label = graphics.Text(pnt1, "")
    return label

# Graphics Object drawers/undrawers
# ===========================

def draw_pumpkin(circ, right, left, smile, win):
    """ function that draws all the pumpkin parts in the window win"""
    circ.draw(win)
    right.draw(win)
    left.draw(win)
    smile.draw(win)

def undraw_pumpkin(circ, right, left, smile):
    """ function that undraws all the pumpkin parts """
    circ.undraw()
    right.undraw()
    left.undraw()
    smile.undraw()

# Graphics Object movers (you can have many)
# ===========================
def move_pumpkin(circ, right, left, smile, dx, dy):
    """ function that moves all the pumpkin parts by dx in x and dy in y"""
    circ.move(dx, dy)
    right.move(dx, dy)
    left.move(dx, dy)
    smile.move(dx, dy)
    
def reset_pumpkin(win, rad):
    """ function that moves all the pumpkin parts by dx in x and dy in y"""
    x = WIDTH/2
    y = HEIGHT/2
    circ, right, left, smile = make_pumpkin(x,y,rad,win)
    return circ, right, left, smile



### CLEAN VERSION
# # Graphics Object makers
# # ===========================
# def initialize_window():
#     """ sets up the canvass window for the graphics"""
#     return "" # default value (should be graphics shape)

# def make_pumpkin_circle(x, y, r, win):
#     """ basic function to make circle wrt the center x, y """
#     return "" # default value (should be graphics shape)

# def make_pumpkin_right_eye(x, y, r, win):
#     """ basic function to make the right eye wrt the center """
#     return "" # default value (should be graphics shape)

# def make_pumpkin_left_eye(x, y, r, win):
#     """ basic function to make left eye wrt the center """
#     return "" # default value (should be graphics shape)

# def make_pumpkin_smile(x, y, r, win):
#     """basic function to make eye wrt the center """
#     return "" # default value (should be graphics shape)

# def make_pumpkin(x, y, r, win):
#     """ main pumpkin maker

#         function that calls the other functions to
#         make and return a complex pumpkin
#     """
#     return "", "", "", "" # default 4 values (should be graphics shape)

# def make_circle(xcoord, ycoord, rad, color):
#     """creates a red circle1 at a point pnt1, with a radius rad1"""
#     return "" # default value (should be graphics shape)

# def make_label(xcoord, ycoord):
#     """creates a red circle1 at a point pnt1, with a radius rad1"""
#     return "" # default value (should be graphics shape)

# # Graphics Object drawers/undrawers
# # ===========================

# def draw_pumpkin(circ, right, left, smile, win):
#     """ function that draws all the pumpkin parts in the window win"""
#     pass # performs appropriate actions on shapes

# def undraw_pumpkin(circ, right, left, smile):
#     """ function that undraws all the pumpkin parts """
#     pass # performs appropriate actions on shapes

# # Graphics Object movers (you can have many)
# # ===========================
# def move_pumpkin(circ, right, left, smile, dx, dy):
#     """ function that moves all the pumpkin parts by dx in x and dy in y"""
#     pass # performs appropriate actions on shapes
    
# def reset_pumpkin(win, rad):
#     """ function that moves all the pumpkin parts by dx in x and dy in y"""
#     return "", "", "", "" # default 4 values (should be graphics shape)



