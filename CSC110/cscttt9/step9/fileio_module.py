#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FILE IO module

Has all the input-output functions involving files. 
    
Created on Sun Nov  3 11:57:15 2024

@author: pfrank
"""

def read_high_scores(filename):
    """ Relatively fancy reader of a high-scores text file
    
    It's fancy because it does not fail if the file does not exist already.
    It uses a try/except to "catch" the error and deal with it ourselves. 
    This is an advanced concept.
    """
    high_scores = {}
    high_scores_list = []
    try:
        with open(filename, 'r') as file:
            lines = file.readlines() # each line is a single string
            # now split each line into a list with two values
            for line in lines:
                score_item_pair = line.rstrip().split(",")
                # make score an integer
                score_item_pair[1] = int(score_item_pair[1])
                high_scores_list.append(score_item_pair)
    except IOError:
        print(f"The file {filename} does not Exist!")
    
    
    high_scores = dict(high_scores_list)
    return high_scores


def write_high_scores(filename, high_scores):
    """ Relatively fancy reader of a high-scores to a text file
    
    It's fancy because it does not fail if the file does not exist already.
    It uses a try/except to "catch" the error and deal with it ourselves. 
    This is an advanced concept.
    """
    try:
        # Save updated scores
        # ---------------
        # NOTE this function assumes scores are already sorted
        
        # nos write high_scores_sorted to file
        with open(filename , 'w') as fwrite:  
            for key, value in high_scores.items():  
                fwrite.write(f"{key},{value}\n")
    except IOError:
        print(f"The file {filename} does not Exist!")

    return 
