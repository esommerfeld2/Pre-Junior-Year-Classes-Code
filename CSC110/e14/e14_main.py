"""
Main file for the Pumpkin Game

Pablo Frank and Yak Imechi 2024

Note: In case you overwrite the original data:
Mar 999
Pablo 42
Yak 029
"""
import mod_text_IO
import mod_app


# Main
# ===========================
def main():
    """ Does any setup work and then calls the game stages """
    
    filename = "data.txt"
    # Many action functions can be called here
    mod_text_IO.top_menu(filename)
    # This calls the main app code
    mod_app.app_loop(filename)
    
    print("Bye Bye")

if __name__ == "__main__":
    main()
    
    