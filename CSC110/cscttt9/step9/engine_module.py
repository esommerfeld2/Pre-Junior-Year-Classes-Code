#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ENGINE module

Has all the "brains" behind the program. 
It calls the necessary display functions, and 
keeps track of the necessary game information, including:
    player names and stats, 
    board state, and
    high scores

Created on Sun Nov  3 11:56:29 2024

@author: pfrank
"""

import random
import display_module



# ----------------------------------------------------------------------------
#  FUNCTIONS FOR: INITIALIZING GRAPHICS ELEMENTS
# ----------------------------------------------------------------------------
def init_game_window():
    display_module.init_window()

def init_top_menu():
    display_module.init_top_menu()
    
def init_name_input():
    display_module.init_name_input()    
    
def init_diff_menu():
    display_module.init_diff_menu()    
    
def init_grid():
    display_module.init_grid()  
    
def init_end_menu():
    display_module.init_end_menu()   
    
def init_high_scores():
    display_module.init_high_scores()





# ----------------------------------------------------------------------------
#  FUNCTIONS FOR: HANDLING GAME STATE
# ----------------------------------------------------------------------------
def update_turn(turn, turn_count):
    """
    changes the global turn variable to alternate between 1 and 2 

    Parameters
    ----------
    turn : integer
        1 for player 1; 2 for player 2.
    turn_count : integer
        turn number from 0 to 9.

    Returns
    -------
    urn : integer
        1 for player 1; 2 for player 2. Updated after this turn.
    turn_count : integer
        turn number from 0 to 9. Updated after this turn.

    """
    if turn == 1:
        turn = 2
    else:
        turn = 1
    turn_count+=1
    return turn, turn_count




def update_cells(grid, turn, user_input):
    """
    Updates the correct variable by appending a symbol depending on the turn 
    
    First, it checks to see if user_input is in the interval [1, 9]
        If so, it continues, 
        Otherwise, it returns 0
    Then, it determines which player's turn it is to define the symbol to use
    Lastly, it compares the user_input to the number [1, 9]
        If the user_input is equal to one of them, 
        the conditional for the variable with that number is triggered
            If the variable already has a symbol, return 0,
            Otherwise, it appends the symbol to the variable

    Parameters
    ----------
    grid : list of lists of strings
        3x3 grid of strings containing the game board
    turn : integer
        1 for player 1; 2 for player 2.
    user_input : int
        a number in the range [1,9].

    Returns
    -------
    user_input: int
        the user input for the case a valid input was given
        0 otherwise.

    """    
    if not (1<= user_input<= 9):
        print("INVALID MOVE (bad number)!!")
        return 0
    
    if turn == 1:
        user_symbol = "X"
    else:
        user_symbol = "O"
    
                
    row = (user_input-1)//3
    col = (user_input-1)%3
    if grid[row][col] == "":
        grid[row][col] += user_symbol
        return user_input
    else:
        print(f"INVALID MOVE (cell {user_input} is occupied)!!")
        return 0




# NOTE: The way we are saving the data, 
#   this part is hard to automate with a loop
def check_win(grid, turn, option_selected):
    """
    Checks every combination of 3-variables in a line and returns an integer
    to indicate who won or if there is no winner
    
    The 9 grid locations can have linear coordinates in [1,9] (starting at 1)
    They can also be linear coordinates in [0,8] (starting at 0)
    It can also have [row][col] coordinates 
        from [1][1] to [3][3] (if starting at 1)
        Or from [0][0] to [2][2] (if starting at 0) 
    Using 0-indexing can be more helpful when transform inglinear to grid:
        if the linear coordinate is a, then 
            the row for a is a//3   (try different values from 0 to 8)
            the col for a is a%3     (try different values from 0 to 8)
    Check if any of these groups of three linear locations are the same:
    (0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)

    Parameters
    ----------
    grid : list of lists of strings
        3x3 grid of strings containing the game board
    turn : integer
        1 for player 1; 2 for player 2.

    Returns
    -------
    integer
        0 for nobody, 1: player 1; 2: player 2.

    """
    # This is indexing each element of each tuple using variables a, b, and c
    for a,b,c in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)] :
        # Note this whole if can be asked compactly (see the line below)
        # if grid[a//3][a%ai-1] == grid[b//3][b%bi-1] == grid[c//3][c%ci-1]:
        #     print(f"Player{turn} WINS!!!")
        #     return turn
        # For clarity, hwew is the logic written out explicitly
        ai = a//3   # ai is the row for a
        aj = a%3    # aj is the col for a  
        bi = b//3   # bi is the row for b
        bj = b%3    # bj is the col for b
        ci = c//3   # ci is the row for c
        cj = c%3    # cj is the col for c
        if grid[ai][aj] == grid[bi][bj] == grid[ci][cj] != "":
            if option_selected == "pvp_button":
                print(f"Player{turn} WINS!!!")
            elif option_selected == "pvc_button" and turn == 1:
                print(f"Player{turn} WINS!!!")
            else:
                print("Computer WINS!!!")
            return turn
    return 0

    

def sort_by_score(name_score_pair):
    """ returns the score value in a name,score pair 
    
    This allows the sorted function to sort by a user-defined value
    In this case, the score inside a (player_name, score) pair
    """
    return name_score_pair[1]







# ----------------------------------------------------------------------------
#  FUNCTIONS FOR: COMPUTER GAMEPLAY
# ----------------------------------------------------------------------------
def check_two_out_of_three(grid, a, b, c):
    """ Checks if two out of three cells are in a row 
    
    Checks if two out of three cells have the same symbol 
    and the third is empty.
    If so, returns the third. 
    Otherwise, return -1
    """
    ai = a//3   # ai is the row for a
    aj = a%3    # aj is the col for a  
    bi = b//3   # bi is the row for b
    bj = b%3    # bj is the col for b
    ci = c//3   # ci is the row for c
    cj = c%3    # cj is the col for c
    cell1 = grid[ai][aj]
    cell2 = grid[bi][bj]
    cell3 = grid[ci][cj]
    if cell1 == cell2 != "":
        if cell3 == "":
            return c
    if cell1 == cell3 != "":
        if cell2 == "":
            return b
    if cell2 == cell3 != "":
        if cell1 == "":
            return a    
    return -1

def check_next_win(grid):
    """  Picks any cell that would win the game in the next move """
    for a,b,c in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)] :
        result = check_two_out_of_three(grid, a, b, c)
        if result != -1:
            return result + 1 # +1 to convert to ange [1-9]
    return -1


def make_computer_move(grid, difficulty):
    """ Uses one of three intelligence modes to select computer move
    
    For a DIFFICULTY of 1:
        Picks the next available cell in [1,9] 
    
    For a DIFFICULTY of 2:
        Picks a random leftover cell from the available cells in [1,9]
        
    For a DIFFICULTY of 3:
        Rule 1: Checks if win is in next move and does it.
        Rule 2: Checks if user has 2 in a row and blocks third.
        Rule 3: Picks cell 5 if available
        Rule 4: Picks random cell in [1, 3, 7, 9] if available
        
    
    """
    
    # get the current set of available cells (
    #   doing this every time is not very efficient, but it is fast enough)
    free_list = []
    corner_list = []
    for i in range(3):
        for j in range(3):
            location = (3*i+j) + 1 #converts grid index to range [1,9]
            if grid[i][j] == "": # checks if that location is free
                if difficulty == 1:
                    return location
                else:
                    # save free corners
                    if location in [1, 3, 7, 9]:
                        corner_list.append(location)
                    free_list.append(location)
                    
    if difficulty == 3: # difficulty is 3
        pick = check_next_win(grid)
        if pick != -1:
            return pick
        else:
            if 5 in free_list:
                return 5
            elif corner_list:   # if list not empty
                pick = random.choice(corner_list)
                return pick  
     
    # OTHERWISE: difficulty is 2
    # now pick a random value
    pick = random.choice(free_list)
    return pick          
    






# ----------------------------------------------------------------------------
#  FUNCTIONS FOR: RUNNING GAME STAGES
# ----------------------------------------------------------------------------
def run_top_menu_loop(high_scores):
    """
    Calls the display functions to show the top menu and get the user info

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

    """
    option_selected, player_info, difficulty = display_module.show_top_menu_loop(high_scores)
    
    return option_selected, player_info, difficulty
    


def run_user_turn(grid, turn, turn_count, difficulty, option_selected):
    """
    Runs the sequence of steps for each player turn

    It runs a loop to make sure the input is correct.
        First, It gets the input (which has its own check for a good interval), 
        Then It passess it to the update_cells function
        If it returns a 0 (cell occupied) 
            it prints a warning and lets the loop continue
        Otherwise, it exits out of the checker loop
    Then, it Checks for win conditions, 
        if there is no win, it updates the turn 
        Otherwise, it prints the board and returns the win number.

    Parameters
    ----------
    grid : list of lists of strings
        3x3 grid of strings containing the game board
    turn : integer
        1 for player 1; 2 for player 2.
    turn_count : integer
        turn number from 0 to 9.

    Returns
    -------
    win : int
        returns 0 if there is no win; the winner number otherwise.
    turn : integer
        1 for player 1; 2 for player 2. Updated after this turn.
    turn_count : integer
        turn number from 0 to 9. Updated after this turn.

    """
    
    
    result = -1
    if option_selected == "pvp_button" or (option_selected == "pvc_button" and turn == 1):
        
        # Checker loop. Will not let you pick a used cell ---------------------
        input_ok = True
        while input_ok:
            cell_name = display_module.get_input()
            cell_digit = int(cell_name[4])
            result = update_cells( grid, turn, cell_digit )
            if result == 0:
                print("INPUT ERROR: Cell is occupied, try again")
            else:
                input_ok = False
        # Checker loop END ----------------------------------------------------        

        
    else: # mode is 2 and turn is 2
        computer_pick = make_computer_move(grid, difficulty)
        print("Computer Move: ",computer_pick)
        result = update_cells( grid, turn, computer_pick )
        
    win = check_win(grid, turn, option_selected)
    display_module.update_grid(result, turn)
    
    if win == 0:
        turn, turn_count = update_turn(turn, turn_count)

    display_module.print_board(grid, turn_count)
     
    
    return win, turn, turn_count





def run_game_loop(option_selected, player_info, difficulty, high_scores):
    """
    Runs the actual sequence of gameplay for TTT
    
    After each round of game, the function let's the user pick between: 
        running another game round or quitting to main menu

    Parameters
    ----------
    mode : int
        game mode for 1: PvP or 2: PvC.
    player_info : list
        list with two 2-tuples:
            [(player1_name, player1_record), (player2_name, player2_record)]
    high_scores : dictionary
        Name:score key:value pairs.

    Returns
    -------
    high_scores : ditionary
        Updated
        Name:score key:value pairs..

    """
    
    ## GAME STATE: 
    # -------------------------------
    # The set of variables that keeps track of the condition of your game
    grid = [["", "", ""],["", "", "",],["", "", ""]] # holds the game board 
    turn = 1            # The user number who's turn it is
    turn_count = 0      # Keeps track of the number of rounds
    win = 0             # flag for win condition
    
    player1_name = player_info[0][0]
    player2_name = player_info[1][0]
    player1_record = player_info[0][1]
    player2_record = player_info[1][1]

    

    # Set up the "play forever" loop
    while True:
        # Show the grid elements
        # --------------------------
        # display_module.print_board(grid, turn_count)    
        display_module.draw_grid(grid, turn_count)
        
        # Loop running turns
        # ---------------
        while turn_count < 9 and win == 0: 
            win, turn, turn_count = run_user_turn(grid, turn, turn_count, difficulty, option_selected)
        
        
        if win == 0: # there was a tie
            print("TIE!")
        else:
            display_module.undraw_grid()
            
            # Update scores
            # ---------------
            # fancy way to add ne to winner and sibstract one from loser
              
            p1_modification = 1         # player 1 won
            p2_modification = -1        # player 2 lost
            if turn == 2:      
                p1_modification = -1    # player 1 lost
                p2_modification = 1     # player 2 won
                
            
            # if player 1 exists in high scores
            if len(player1_record) != 2:
                print("ERROR in record for player:",player1_name)
            else: # Otherwise add new item!
                player1_record[1] += p1_modification
                high_scores[player1_record[0]] = player1_record[1]
                
            
        
            if len(player2_record) != 2:
                print("ERROR in record for player:",player2_name)
            else: # Otherwise add new item!
                player2_record[1] += p2_modification
                high_scores[player2_record[0]] = player2_record[1]  


        display_module.undraw_shapes_elements()  
        display_module.undraw_grid()
        # Check if user wants to exit forever play or continue
        next_step = display_module.show_end_menu_loop()
        
        # keep_playing = False
        if next_step == "main_button":
            print ("Returning to Main Menu.")
            display_module.undraw_end_menu()
            # Same as keep_playing = False
            break # quits the loop so scores can be updated
        else:
            display_module.undraw_end_menu()
            turn = 1
            turn_count = 0
            win = 0
            grid = [["", "", ""],["", "", "",],["", "", ""]]            
            display_module.print_board(grid, turn_count)
            

    
    #IF forever play is exited:
        
    # SORT high scores
    # ---------------
    high_scores = dict(sorted(high_scores.items(), reverse = True, key = sort_by_score))
    
    return high_scores
