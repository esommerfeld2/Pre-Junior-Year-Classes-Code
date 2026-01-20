"""
Created on Thu Apr  4 10:47:49 2024

@author: pablofrankbolton
"""

# Utility functions
# ===========================
def get_file_info(filename):
    """obtains a dictionary from the file"""
    # example file read
    with open(filename, "r") as f_read:
        content_lines = f_read.readlines()

    # SETUP ACTIONS (with Graphics)
    # ===========================

    # Makes struct with data info nwednwednwed
    read_dict = {}
    for line in content_lines:
        pair = line.split()
        read_dict [ pair[0] ] = pair[1]
    return read_dict

def write_to_file(filename, dict_info, name, score, old_player):
    """updates the file with dictionary info for a user govemn a new score"""
    # Do some "After Loop" actions
    if old_player:
        dict_info [ name ] = score
        with open(filename, "w") as f_write:
            for pair in dict_info.items():
                f_write.write(f"{pair[0]} {int(pair[1]):03d}\n")
    else:
        with open("data.txt", "a") as f_write:
            f_write.write(f"{name} {int(score):03d}\n")

def print_dictionary(dict_data):
    """Does a fancy print of the dictionary"""
    if dict_data == None:
        print("\n*** Dictionary is EMPTY!!! ***\n")
        return
    pairs = dict_data.items()
    print("\n*** Dictionary Contents:***")
    print(16*"-")
    print("{")
    for name, score in pairs:
        print(f"\tPlayer {name:10s} : has {score:3s} points")
    print("}\n")


### CLEAN VERSION
# Utility functions
# ===========================
# def get_file_info(filename):
#     """updates the file with dictionary info for a user govemn a new score"""
#     return "" # default value (should be dictionary of scores)

# def write_to_file(filename, dict_info, name, score, old_player):
#     """Does a fancy print of the dictionary"""
#     pass # performs appropriate actions on file

# def print_dictionary(dict_data):
#     """Does a fancy print of the dictionary"""
#     pass # performs appropriate actions 


