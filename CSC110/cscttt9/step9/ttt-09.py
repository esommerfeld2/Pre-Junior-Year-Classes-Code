#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TTT-08
Tic-Tac-Toe Game created with
    * 9 variables
    * simple printing
    * using functions
    * using main    
    * using conditionals
    * using loops
    * using containers
    * using File I/O and "AI"
    * with MODULES
    * NO Graphics
    
    
    # File dependencies:
        
        ttt-08.py --------> engine_module.py ------> display_module.py
                    \
                     \----> fileio_module.py
    
Created on Sun Nov  3 11:54:40 2024

@author: pfrank
"""

import engine_module
import fileio_module

def main():
    """
    Runs the GAME SEQUENCE, calling the sequence of functions to run the game

    Returns
    -------
    None.

    """
    
    # READ high scores
    # ---------------
    scores_file = "TTT_high_scores.txt"
    high_scores = fileio_module.read_high_scores(scores_file)
    
    # Make top_menu, diff_menu, and grid elements
    # --------------------------
    engine_module.init_game_window()
    engine_module.init_top_menu()
    engine_module.init_name_input()
    engine_module.init_diff_menu()
    engine_module.init_end_menu()
    engine_module.init_grid()
    engine_module.init_high_scores()

    
    
    # Run Game until user selects quit
    while True:

        # TOP MENU
        # ---------------
        option_selected, player_info, difficulty = engine_module.run_top_menu_loop(high_scores)
        
        
        # Get user selection
        # ---------------

        if option_selected == "quit_button": 
            break # exits menu loop

    
    
        # Run Game
        # ---------------
        high_scores = engine_module.run_game_loop(option_selected, player_info, difficulty, high_scores)
    
    
    # WRITE high scores
    # ---------------
    fileio_module.write_high_scores(scores_file, high_scores)

    print("The End")
    

if __name__ == "__main__":
    main()