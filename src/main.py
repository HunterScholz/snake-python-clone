#!/usr/bin/env python3

import pynput
from os import get_terminal_size, system
from time import sleep
from game import *
import cursor

# Prevent user input from being displayed on the terminal
def hide_stdin():
    system("stty -echo")
    cursor.hide()

# Allow user input to be displayed on the terminal
def show_stdin():
    system("stty echo")
    cursor.show()

def main():
    hide_stdin()
    size = get_terminal_size()
    # Divide the width by 2 to account for the fact that a block is 2 characters wide
    width = int(size.columns / 2) 
    height = int(size.lines - 2)
    paused = False
    game = Game(width, height)

    def toggle_pause():
        nonlocal paused
        paused = not paused

    def on_press(key):
        direction = {
            pynput.keyboard.Key.up: UP,
            pynput.keyboard.Key.down: DOWN,
            pynput.keyboard.Key.left: LEFT,
            pynput.keyboard.Key.right: RIGHT,
        }

        if key in direction:
            game.set_direction(direction[key])
        elif key == pynput.keyboard.Key.esc:
            game.game_over = True
        elif key == pynput.keyboard.Key.space:
            toggle_pause()


    with pynput.keyboard.Listener(on_press=on_press) as listener:
        while not game.game_over:
            if not paused:
                if game.update():
                    game.draw()
            else:
                print("\rPaused", end="")
            sleep(0.1)
        print()
        show_stdin()

if __name__ == "__main__":
    main()