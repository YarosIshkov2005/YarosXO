import tkinter as tk
from YarosXO import GameEngine

root = tk.Tk()
root.title("YarosXO (TicTacToe)")
root.resizable(False, False)

game = GameEngine(root)

THEMES = {
    "light": {
        "buttonwidth": 9, "buttonheight": 6, "fontfamily": "Helvetica", "fontsize": 7, "fontweight": "bold",
        "bgcolor": "#FFFFFF", "gridcolor": "#FFFFFF", "fontcolor": "#000000", "activegridcolor": "#D3D3D3", "activefontcolor": "#FFFFFF", "edgecolor": "#C3C3C3", "borderwidth": 0
    }
}

config = {**THEMES["light"]}

game.logger_mode(True, "YarosXO.log", "DEBUG", "w", "utf-8")

game.import_dependencies()
game.show_error_message(True)
game.set_sound_volume(0.5)

game.render_window(**config)

root.mainloop()