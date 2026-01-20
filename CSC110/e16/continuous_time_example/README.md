continuous_time_example


This is a single-file example of how to run a continuously moving time, at a fixed pace, while "player" actions can happen at different rates.

Actions: 

  * Press any key to have the character jump. Note how the "jump" is just a sequence of movements following an decelerating and then accelerating hights.
  * click on the red stop button to end the game
  * if you wait 10 seconds, the game ends by itself

Note that this is in a single file for simplicity, but a proper modular breakdown would let hyou use a main.py file, an engine_module.py file, and a display_module.py file. To do this, you would just move functions to their module, and call them from where they are needed (after importing the module).

