# Structure of the Project

## `main.py`

This file contains the main loop of the game, it is reponsible for controls.

- `hide_stdin()` / `show_stdin()`
    - Prevents and allows the user input from displaing on the termnial respectively
- `main()`
    - Hides the input and then changes the size of the terminal
    - Generates a new `Game` object
    - `on_press()`
        - Checks the input and calls direction functions, pauses the game, or exits
    - Creates a listener to check if the game is paused, otherwise is constantly updates the `Game` object

## `game.py`

This file contains the logic of the game, it is reponsible for the snake, the food, the score, the rendering, etc.

- Sets the colors of the border, snake, food, and empty space
- `class MatrixChange`
    - Manager object to manipulate the location of the `Matrix`
- `class Matrix`
    - `init()`
    - `print_at()` 
        - Prints the location of the matrix
    - `update()`
        - Changes the values in the `MatrixChange` object
    - `draw()`
        - For each change of location in the `MatrixChange` object, the matrix's location is printed
- `class Game`
    - `spawn_food()`
        - Places a food within the boundry, and updates it as long as the food exists
        - If the food is gone, it calls `spawn_food()` again
    - `init()`
        - Sets the size of the snake, spawns food, sets the score to 0, and draws the borders of the game
    - `set_direction()`
        - Sets the direction that the snake is facing
    - `draw()`
        - Draws the matrix and prints it, alongside the score
    - `update()`
        - Adds one segment to the snake in the direction it is facing
        - Checks if the snake is out of bounds or had collided with itself, in either case it ends the game
        - If the snake has run into the food, the last segment of the snake is not deleted, otherwise it is deleted
    - `end()`
        - Stops updating the game by setting `game_over` to True
        - Tells the player they have lost, and stops the game

## `colors.py`

This file contains the colors used in the game. Each color is a constant global variable.