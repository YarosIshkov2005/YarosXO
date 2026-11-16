# YarosXO

**This project is no longer supported, as a new one is being developed Holmium File Explorer: https://github.com/TermoRadiactiveCat/Holmium-File-Explorer.git**

My second library, where I implemented the classic game: Tic-Tac-Toe, using Tkinter for the frontend and Pygame for the backend. Enjoy 😉!

## Table of Contents

1. [How It Works](#-how-it-works)
2. [Methods](#-methods)
3. [Installation](#-installation)
4. [Usage Example](#-usage-example)
5. [Features](#-features)
6. [Errors and Solutions](#-errors-and-solutions)

## ⚙️ How It Works

• Let's start by examining the `player_input` function from the main `GameEngine` class, as it is essentially the heart of our game (or library). It all begins when a button (cell) pressed by the user calls `player_input` via a lambda function, passing in the parameters `r` (row) and `c` (col). In other words, the button communicates its position in a two-dimensional grid: `row` is the row where the button is located, and `col` is the column. `player_input` accepts these parameters and begins processing the input. Processing starts after a short 100ms delay to prevent overly rapid clicks. Then, the condition `if screen_touch and not game_over` is checked. Here, `screen_touch` is a flag that blocks player input during `player_input` execution (default is `True`, changes to `False` during processing). `game_over` is the game completion flag (default `False`, becomes `True` when the game ends). This check doesn't change `game_over` but ensures it is `False`. Next, it checks `if game_board[r][c] == " "`, where `game_board` is a 2D list (the game board), and `" "` denotes an empty cell. If the cell is empty, it is assigned the current player's symbol: `game_board[r][c] = current_player`. `current_player` is a variable storing the current player's symbol ("X" or "O"), initially set to "X". The symbol is then displayed in the cell: `board_buttons[r][c].config(text=game_board[r][c])`. The `play_sound` function from the `SoundEngine` class is called to play a button click sound (if Pygame is available, checked via `if dependencies_ok`). The `sound_num` flag is used as a key for the `sounds` dictionary in the same class, which stores relative paths to sound files (e.g., `{0: "click_button.mp3"}`). If `sound_num = 0`, "click_button.mp3" is played. After the sound, one of the main checks is performed: `if winner := game_result.check_win`. Here, the Walrus operator assigns the return value of `check_win` (from the `WinChecker` class) to `winner`. The `Winner` label is updated to display the winner's symbol (the value of `winner`). A victory sound is played via `play_sound`, and a pop-up notification informs about the player's win. Clicking OK sets `game_over` to `True` and awards a point to the winning player (counters `count_x` and `count_o` are incremented by +1 for each win). The `Count` label (score display) is updated. Then, a score limit check is performed: `if count_x > 99 or count_o > 99 or count_draw > 99` (limit of 100 points per player). If true, a sound is played, a pop-up notifies about the limit exceedance, and clicking OK resets the player statistics (sets `count_x`, `count_o`, `count_draw` to 0). The `Count` label is updated. If no win is detected, a draw check is performed: `if game_result.board_is_full`. `board_is_full` (from `WinChecker`) checks if the board is full (`all([cell != " " for row in game_matrix for cell in row])`), returning `True` for a draw (board full, no winner) and `False` otherwise. If it's a draw, the `Winner` label becomes "--", a sound is played, a pop-up notifies about the draw, and clicking OK increments `count_draw` by +1 (a draw is counted for both players). The `Count` label is updated, and `game_over` is set to `True`. The next player's turn is set: `current_player = players.player_toggler`. `player_toggler` (from the `Players` class) toggles players using a ternary operator: `current_player = "O" if current_player == "X" else "X"`, and returns the next player's symbol. The `Player` label is updated to show the current player's symbol. If the game continues (`if not game_over`) or if the cell was occupied, `screen_touch` is set back to `True` to unblock input. This concludes the `player_input` function.

• Next, let's look at the `render_window` function from the `GameEngine` class, which creates and renders the game's GUI. This function is called by the user in the executable file and accepts a configuration dictionary (see Usage Example) as `**kwargs`. It also has a built-in dictionary `expected_params` with default parameter values. A `for` loop validates the parameters (`if key in kwargs` / `if key not in expected_params`) and their values, then creates a new `config` dictionary. Variables for window theme, labels, board/cells, buttons, etc., are assigned values from `config` (keys from `expected_params`, values overridden by the user's dictionary). Labels `Player`, `Winner`, and `Count` (player statistics) are created. The function then creates the board using a pre-made 1D list `board_buttons` and an additional 1D list `row_buttons` (which arranges buttons in rows/lists within `board_buttons`), transforming it into a 2D 3x3 matrix of buttons/cells using `for` loops. These loops also assign each button's position (i.e., `row` (r) and `col` (c) values, which are later used in `player_input`) via `range()`. Finally, the function creates a "New Game" button to reset the round/game. This concludes the `render_window` function.

• Third, we examine the `player_toggler` function from the `Players` class, which toggles players and is the only function in this class. The class has its own `current_player` (isolated from the one in `GameEngine`), initially set to "X". `player_toggler` uses the ternary operator `current_player = "O" if current_player == "X" else "X"` to switch players. It then returns the next player's symbol, which is assigned to the `current_player` in `GameEngine`. This concludes the `player_toggler` function.

• Fourth, the `board_is_full` function from the `WinChecker` class checks if the board is full (a draw). `game_board` is passed to the class constructor. The function returns the result of `all([cell != " " for row in game_board for cell in row])` — `True` if the board is full (draw), `False` otherwise. This concludes the `board_is_full` function.

• Fifth, the `check_win` function from the `WinChecker` class checks for winning moves and returns the winning player's symbol. It uses `for` loops to check rows:

```
if game_board[row][0] == game_board[row][1] == game_board[row][2] != " "
```

Columns:

```
if game_board[0][col] == game_board[1][col] == game_board[2][col] != " "
```

Diagonals (no loop):

```
if game_board[0][0] == game_board[1][1] == game_board[2][2] != " "
```

The function returns the first symbol of the winning line: for rows, columns, and the right diagonal — `game_board[row][0]`, `game_board[0][col]`, `game_board[0][0]`; for the left diagonal — `game_board[0][2]`. If no win is found, it returns `None`. This concludes the `check_win` function.

• Sixth, the `import_dependencies` function from `GameEngine` initializes all other classes: `Players`, `WinChecker`, `CheckDependencies`, `SoundEngine`. This function is called by the user in the executable file and takes no parameters. The initialized classes are assigned to variables for use in other functions. If dependencies (Pygame) are installed, the flag `dependencies_ok` (default `False`) becomes `True`, and the `SoundEngine` class is initialized (via `if dependencies_ok`). Otherwise, `dependencies_ok` remains `False`, and `SoundEngine` is not initialized. This concludes the `import_dependencies` function.

• Seventh, the `check_dependencies` function from the `CheckDependencies` class (the only function in the class) imports and checks for the `pygame.mixer` module. If Pygame imports successfully, it initializes the mixer (`mixer.init()`), sets `dependencies_ok` (the class has its own `dependencies_ok`, isolated from `GameEngine`) to `True`, and returns these via `get_mixer` and `get_result`. If Pygame fails to import, `dependencies_ok` remains `False`, and an error message is returned via `get_message`. This concludes the `check_dependencies` function.

• Eighth, the `play_sound` function from the `SoundEngine` class (the only function in the class) plays sound effects. It accepts `sound_num` as a parameter and references the `sounds` dictionary in the same class. If `sound_num` matches a key in `sounds`, the corresponding sound file path is stored in `sound`. Then, `if os.path.exists(sound)` checks if the file exists. If so, `sound` is loaded via `mixer.music.load(sound)`, and `mixer.music.play()` plays the sound file. This concludes the `play_sound` function.

• Ninth, the `reset_game` function fully resets the game (starts from scratch). First, it checks `if count_x > 0 or count_o > 0 or count_draw > 0`. If true, a dialog prompts the user to restart the game. Clicking "Yes" resets `count_x`, `count_o`, `count_draw` to 0. Regardless of the choice, the `Count` label is updated. Then, it checks `if not screen_touch` (if `screen_touch` is `False`, set to `True`), `if game_over` (if `True`, set to `False`), and `if current_player == "O"` (if so, set to "X"). The `Player` label is updated to "X", and `Winner` becomes "--". Using `for` loops, `game_board` and the cell buttons are cleared. A reset sound is played. This concludes the `reset_game` function.

We've covered only the functions called or used by the library itself. There are also methods — functions called and configured by the user in the executable file. The library doesn't control them directly but uses parameters from them to configure the interface. We'll discuss them in the Methods section.

## 🔮 Features

• The `GameEngine` and `Players` classes have their own isolated `current_player` variables, both initially set to "X". However, there is a dependency:

```
- Players:

current_player = "X"
current_player = "O" if current_player == "X" else "X"
return current_player

- GameEngine:

current_player = players.player_toggler
```

As we can see, although the variables are isolated, the `current_player` in `GameEngine` directly depends on the `current_player` in `Players` — `player_toggler` returns the next player's symbol, and `GameEngine`'s `current_player` is set to that symbol.

• The `GameEngine` and `CheckDependencies` classes also have their own isolated `dependencies_ok` flags (initially `False`), but they are linked:

```
- CheckDependencies:

dependencies_ok = False
...
dependencies_ok = True

- GameEngine:

dependencies_ok = False
...
dependencies_ok = dependencies.get_result
```

For displaying pop-up error messages about import errors, there is a user method `show_error_message`, which we'll cover in the Methods section.

• Sound files are located using the `sounds` dictionary, where `sound_num` corresponds to one of the keys:

```
sounds = {
    0: "YarosXO_click_button.mp3",
    1: "YarosXO_reset_game.mp3",
    2: "YarosXO_game_win.mp3",
    3: "YarosXO_game_over.mp3",
    4: "YarosXO_game_limit.mp3"
}
...
sound = sounds[sound_num]
...
mixer.music.load(sound)
mixer.music.play()
```

If `sound_num = 0`, "YarosXO_click_button.mp3" (cell click) is played; if 1, "YarosXO_reset_game.mp3" (reset sound); if 2, "YarosXO_game_win.mp3" (win sound); etc. The dictionary can be easily extended by adding a new sound file:

```
{5: "Your_sound.mp3"}
```

Then, call `play_sound` where needed, passing `sound_num` as a parameter, after checking for dependencies (Pygame) and setting `sound_num` to the corresponding dictionary key:

```
if dependencies_ok:
    sound_num = 5
    game_sounds.play_sound(sound_num)
```

## 🗂️ Methods

### 📑 Method Descriptions

• Besides the main functions, the library has methods called and configured by the user in the executable file. Let's review them.

• `logger_mode` — an optional method (called at the user's discretion). Handles logging of events or errors in the library. It accepts 5 parameters. The first mandatory parameter is `enabled`, a boolean value (True or False) that turns the logger on/off (default False). The second optional parameter is `name`, the log file name. Note: The file name should not start with a dot (as dots denote hidden files) and should end with `.log` (the default file name is "YarosXO.log"). The third optional parameter is `level`, the logging level (DEBUG, INFO, WARNING, ERROR) that sets the logging level (default "DEBUG"). The fourth optional parameter is `mode`, the log file write mode ("a" or "w", but not "x"). If "a", the file is appended; if "w", the file is overwritten on each library run (default "w" to save memory). The fifth optional parameter is `encoding`, the encoding (utf-8, latin-1) for the file (default utf-8). Parameters can be in any case, as `lower()` and `upper()` are used to adjust case (e.g., "debug" -> "DEBUG", "W" -> "w", "UTF-8" -> "utf-8").

• `show_error_message` — an optional method that displays a pop-up notification about the "Pygame not found" import error. It takes one mandatory parameter `enabled`, a boolean value (True or False) that turns the notification on/off (default False).

• `set_sound_volume` — an optional parameter that sets the volume level for sound effects. It takes one optional parameter `volume`, a float between 0.0 and 1.0 (11 volume levels) that sets the current volume (default 0.5, i.e., 50% volume).

## ❌ Errors and Solutions

• `ValueError: Incorrect enabled value 'enabled'. Use bool value: True or False` — occurs when an incorrect value is specified (i.e., not a boolean).
» Solution: Specify a boolean value — True to enable the logger, False to disable it (default False).

• `NameError: Incorrect logfile name 'name'. For example 'logfile.log' in str` — occurs when an invalid file name is specified (e.g., starts with a dot or has the wrong extension).
» Solution: Specify a valid file name, e.g., "logfile.log". The file name must be a string (default is "YarosXO.log").

• `ValueError: Unknown level 'level'. Use levels: 'DEBUG (10)', 'INFO (20)', 'WARNING (30)', ERROR (40)' in str` — occurs when an unknown logging level is specified (not one of "DEBUG", "INFO", "WARNING", "ERROR"; CRITICAL is not used here).
» Solution: Specify one of the standard levels above. The value must be a string (default "DEBUG").

• `ValueError: Unsupported write mode 'mode'. Use write modes: "a" or "w"` — occurs when an unsupported write mode is specified (e.g., "x", which creates an exclusive file and causes an error if it already exists).
» Solution: Specify a supported write mode "a" or "w". The value must be a string (default "w", to save memory).

• `ValueError: Unsupported encoding 'encoding'. Use encodings: "utf-8" or "latin-1"` — occurs when an unsupported encoding is specified (e.g., "utf-16").
» Solution: Specify a supported encoding "utf-8" or "latin-1". The value must be a string (default "utf-8").

• `Pygame not found` appears as a pop-up notification if Pygame could not be imported.
» Solution: Ensure Pygame is installed and supported. If not, install it via `pip install pygame`.

• `ValueError: Unsupported volume level 'volume'. Use volume levels: 0.0 - 1.0` / `ValueError: Incorrect value 'volume'. Use float value: 0.0 - 1.0` — occurs when an invalid volume level is specified (e.g., greater than 1.0).
» Solution: Specify a volume level between 0.0 and 1.0. The value must be a float (default 0.5, or 50%).

## 📦 Installation

Before using, ensure you have Python 3.7 or higher installed.

Install the library directly from GitHub:

```bash
pip install git+https://github.com/YarosIshkov2005/YarosXO.git
```

For sound effects, install Pygame:

```bash
pip install pygame
```

## 🚀 Usage Example

A simple example of launching the game with theme customization:

```python
import tkinter as tk
from YarosXO import GameEngine

# Create the main window
root = tk.Tk()
root.title("YarosXO")
root.resizable(False, False)

# Initialize the game engine
game = GameEngine(root)

# Configure the logger (optional)
game.logger_mode(True, "YarosXO.log", "DEBUG", "w", "utf-8")

# Import dependencies (mandatory)
game.import_dependencies()

# Enable error messages (optional)
game.show_error_message(True)

# Set sound volume (optional, if Pygame is installed)
game.set_sound_volume(0.5)

# Customize appearance
config = {
    "buttonwidth": 9,
    "buttonheight": 6,
    "fontfamily": "Helvetica",
    "fontsize": 7,
    "fontweight": "bold",
    "bgcolor": "#FFFFFF",
    "gridcolor": "#FFFFFF",
    "fontcolor": "#000000",
    "activegridcolor": "#D3D3D3",
    "activefontcolor": "#FFFFFF",
    "edgecolor": "#C3C3C3",
    "borderwidth": 0
}

# Launch the game
game.render_window(**config)

# Start the main loop
root.mainloop()
```

## 📄 License

This project is distributed under the MIT License. For more details, see the [LICENSE](LICENSE) file.

---

Developed with ❤️ by TermoRadiactiveCat (TermoRadiactiveCat).
