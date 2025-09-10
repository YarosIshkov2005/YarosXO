import tkinter as tk
from tkinter.messagebox import showinfo, showerror, askyesno
import logging
import os

class GameEngine:
    def __init__(self, master):
        self.master = master
        
        self.game_board = [[" " for _ in range(3)] for _ in range(3)]
        self.board_buttons = []
        
        self.current_player = "X"
        self.error_msg = " "
        
        self.logger_levels = (
            "DEBUG", "INFO",
            "WARNING", "ERROR"
        )
        self.logger_modes = ("a", "w")
        self.logger_encodings = ("utf-8", "latin-1")
        
        self.logger = None
        self.mixer = None
        self.dependencies_ok = False
        self.screen_touch = True
        self.game_over = False
        
        self.sound_num = 0
        self.count_x = 0
        self.count_o = 0
        self.count_draw = 0
        
        self.debug_grid_color = " "
        self.debug_fg_color = " "
        
    def logger_mode(self, enabled=False, name="YarosXO.log", level="DEBUG", mode="w", encoding="utf-8"):
        level = level.upper()
        mode = mode.lower()
        encoding = encoding.lower()
        
        if not isinstance(enabled, bool):
            raise ValueError(f"Incorrect enabled value '{enabled}'. Use bool value: True or False")
            
        if self.logger and self.logger.handlers:
            for handler in self.logger.handlers[:]:
                self.logger.removeHandler(handler)
                    
        if name.startswith(".") or not name.endswith(".log"):
            raise NameError(f"Incorrect logfile name '{name}'. For example: 'logfile.log' in str")
                
        if not isinstance(level, str) or level not in self.logger_levels:
            raise ValueError(f"Unknown level '{level}'. Use levels: 'DEBUG (10)', 'INFO (20)', 'WARNING (30)', 'ERROR (40)' in str")
                    
        if not isinstance(mode, str) or mode not in self.logger_modes:
            raise ValueError(f"Unsupported write mode '{mode}'. Use write modes: 'a' or 'w' in str")
                    
        if not isinstance(encoding, str) or encoding not in self.logger_encodings:
            raise ValueError(f"Unsupported encoding '{encoding}'. Use encodings: 'utf-8' or 'latin-1' in str")
                    
        self.logger = logging.getLogger("YarosXO_logger")
        self.logger.setLevel(level)
                    
        file_handler = logging.FileHandler(
            filename=name,
            mode=mode,
            encoding=encoding
        )
        file_handler.setLevel(level)
                    
        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s - %(lineno)s \n")
        file_handler.setFormatter(formatter)
                    
        self.logger.addHandler(file_handler)
        
    def import_dependencies(self):
        dependencies = CheckDependencies(self.logger)
        self.mixer = dependencies.get_mixer()
        self.dependencies_ok = dependencies.get_result()
        self.error_msg = dependencies.get_message()
        
        self.players = Players(self.logger)
        self.game_result = WinChecker(self.game_board)
        
        if self.dependencies_ok:
            self.game_sounds = SoundEngine(self.logger, self.mixer)
        self.widgets_container()
        
    def show_error_message(self, show=True):
        if show and not self.dependencies_ok:
            showerror(title="Dependency error:", message=self.error_msg)
        if not isinstance(show, bool):
            raise ValueError(f"Incorrect show value '{show}'. Use bool value: True or False")
        
    def widgets_container(self):
        self.frame_player = tk.Frame(self.master)
        self.frame_player.pack(padx=10, pady=5)
        
        self.frame_board = tk.Frame(self.master)
        self.frame_board.pack(padx=5, pady=5)
        
        self.frame_reset = tk.Frame(self.master)
        self.frame_reset.pack(padx=5, pady=5, fill="x")
        
    def set_sound_volume(self, volume=0.5):
        if isinstance(volume, float):
            if 0.0 <= volume <= 1.0:
                self.mixer.music.set_volume(volume)
                if self.logger:
                    self.logger.debug(f"Volume level: {volume}")
            else:
                raise ValueError(f"Unsupported volume level: {volume}. Use volume levels: 0.0 - 1.0")
        else:
            raise ValueError(f"Incorrect value '{volume}'. Use float value: 0.0 - 1.0")
        
    def render_window(self, **kwargs):
        expected_params = {
            "buttonwidth": 4,
            "buttonheight": 3,
            "fontfamily": "Helvetica",
            "fontsize": 10,
            "fontweight": "bold",
            "bgcolor": "#FFFFFF",
            "gridcolor": "#FFFFFF",
            "fontcolor": "#000000",
            "activegridcolor": "#D3D3D3",
            "activefontcolor": "#FFFFFF",
            "edgecolor": "#C3C3C3",
            "borderwidth": 0
        }
        
        for key in kwargs:
            if key not in expected_params:
                if self.logger:
                    self.logger.error(f"Unknown parameter name: '{key}'. Use standart names, for example: buttonwidth")
                raise KeyError(f"Unknown parameter {key}")
            config = {**expected_params, **kwargs}
        
        button_width = config["buttonwidth"]
        button_height = config["buttonheight"]
        
        font_family = config["fontfamily"]
        font_size = config["fontsize"]
        font_weight = config["fontweight"]
        
        bg_color = config["bgcolor"]
        grid_color = config["gridcolor"]
        fg_color = config["fontcolor"]
        active_grid_color = config["activegridcolor"]
        active_font_color = config["activefontcolor"]
        edge_color = config["edgecolor"]
        
        border_width = config["borderwidth"]
        
        self.debug_grid_color = grid_color
        self.debug_fg_color = fg_color
        
        if font_size > button_width:
            if self.logger:
                self.logger.warning(f"Incorrect ratio font_size ({font_size}) > button_width ({button_width}). Use font_size ({font_size}) < button_width ({button_width})")
            raise ValueError(f"Unsupported change font_size ({font_size}) > button_width ({button_width})")
            
        if font_size < 5:
            if self.logger:
                self.logger.warning("Use font_size >= 5")
            raise ValueError(f"The font size is too small ({font_size})")
        
        self.master.config(bg=bg_color)
        
        self.frame_player.config(bg=bg_color)
        self.frame_board.config(bg=bg_color)
        self.frame_reset.config(bg=bg_color)
        
        self.player_label = tk.Label(
            self.frame_player,
            text=f"Player: {self.current_player}",
            font=(font_family, font_size, font_weight),
            background=bg_color,
            foreground=fg_color,
        )
        self.player_label.grid(row=0, column=0, padx=5, pady=5)
        
        self.winner_label = tk.Label(
            self.frame_player,
            text="Winner: --",
            font=(font_family, font_size, font_weight),
            background=bg_color,
            foreground=fg_color
        )
        self.winner_label.grid(row=0, column=1, padx=5, pady=5)
        
        self.player_count = tk.Label(
            self.frame_player,
            text=f"Count X: {self.count_x} | O: {self.count_o} | --: {self.count_draw}",
            font=(font_family, font_size, font_weight),
            background=bg_color,
            foreground=fg_color,
        )
        self.player_count.grid(row=0, column=2, padx=5, pady=5)
        
        for row in range(3):
            row_buttons = []
            for col in range(3):
                button = tk.Button(
                    self.frame_board,
                    text=self.game_board[row][col],
                    font=(font_family, font_size, font_weight),
                    command=lambda r=row, c=col: self.player_input(r, c),
                    width=button_width,
                    height=button_height,
                    background=grid_color,
                    foreground=fg_color,
                    activebackground=active_grid_color,
                    activeforeground=active_font_color,
                    bd=border_width,
                    highlightbackground=edge_color
                )
                button.grid(row=row, column=col)
                row_buttons.append(button)
            self.board_buttons.append(row_buttons)
            
        self.reset_button = tk.Button(
            self.frame_reset,
            text="New game",
            font=(font_family, font_size, font_weight),
            command=self.reset_game,
            background=grid_color,
            foreground=fg_color,
            activebackground=active_grid_color,
            activeforeground=active_font_color,
            bd=border_width,
            highlightbackground=edge_color
        )
        self.reset_button.pack(fill="x")
            
    def player_input(self, r, c):
        self.master.after(100)
        
        if self.screen_touch and not self.game_over:
            self.screen_touch = False
            
            if self.game_board[r][c] == " ":
                self.game_board[r][c] = self.current_player
                self.board_buttons[r][c].config(text=self.game_board[r][c])
                
                if self.dependencies_ok:
                    self.sound_num = 0
                    self.game_sounds.play_sound(self.sound_num)
                
                if self.logger:
                    self.logger.debug(f"Set {self.current_player} to game_board : [{r}][{c}]")
                
                if winner := self.game_result.check_win():
                    if self.dependencies_ok:
                        self.sound_num = 2
                        self.game_sounds.play_sound(self.sound_num)
                    
                    self.winner_label.config(text=f"Winner: {winner}")
                    showinfo(title="You win:", message=f"Player {winner} has won!")
                    self.game_over = True
                    
                    if self.logger:
                        self.logger.info(f"Game complete. Winner: {winner}")
                
                    if self.current_player == "X":
                        self.count_x += 1
                    else:
                        self.count_o += 1
                        
                    if self.logger:
                        self.logger.info(f"Player count X: {self.count_x} | O: {self.count_o} | --: {self.count_draw}")
                    
                    if self.count_x > 99 or self.count_o > 99 or self.count_draw > 99:
                        if self.dependencies_ok:
                            self.sound_num = 4
                            self.game_sounds.play_sound(self.sound_num)
                        showinfo(title="Count excedeed:", message=f"Excedeed: {self.count_x}/{self.count_o} | {self.count_draw}")
                        
                        if self.logger:
                            self.logger.debug(f"Game limit excedeed {self.count_x}/{self.count_o} | {self.count_draw}")
                            
                        self.count_x = 0
                        self.count_o = 0
                        self.count_draw = 0
                    
                    self.player_count.config(text=f"Count X: {self.count_x} | O: {self.count_o} | --: {self.count_draw}")
                else:
                    if self.game_result.is_board_full():
                        if self.dependencies_ok:
                            self.sound_num = 3
                            self.game_sounds.play_sound(self.sound_num)
                        self.winner_label.config(text="Winner --")
                        showinfo(title="You lose:", message="It’s a draw!")
                        self.count_draw += 1
                        self.game_over = True
                        
                        if self.logger:
                            self.logger.info("Game over. Draw")
                        self.player_count.config(text=f"Count X: {self.count_x} | O: {self.count_o} | --: {self.count_draw}")
                        
                    self.current_player = self.players.player_toggler()
                    self.player_label.config(text=f"Player: {self.current_player}")
                
                    if not self.game_over:
                        self.board_buttons[r][c].config(
                            background=self.debug_grid_color,
                            foreground=self.debug_fg_color
                        )
                        self.screen_touch = True
            else:
                self.screen_touch = True
                if self.logger:
                    self.logger.debug(f"Cell game_board : {[r]}{[c]} is busy")
                        
    def reset_game(self):
        if self.count_x > 0 or self.count_o > 0 or self.count_draw > 0:
            result = askyesno(title="Reset game", message=f"Reset count {self.count_x}/{self.count_o} | {self.count_draw}")
            if result:
                self.count_x = 0
                self.count_o = 0
                self.count_draw = 0
                
                if self.logger:
                    self.logger.debug(f"Game limit reset X: {self.count_x} | O: {self.count_o} | --: {self.count_draw}")
                self.player_count.config(text=f"Count X: {self.count_x} | O: {self.count_o} | --: {self.count_draw}")
        
        if not self.screen_touch:
            self.screen_touch = True
        if self.game_over:    
            self.game_over = False
        if self.current_player == "O":
            self.current_player = "X"
            self.players.current_player = "X"
        
        self.player_label.config(text=f"Player: {self.current_player}")
        self.winner_label.config(text="Winner: --")
            
        for row in range(3):
            for col in range(3):
                self.game_board[row][col] = " "
                self.board_buttons[row][col].config(text=self.game_board[row][col])
                
        if self.logger:
            self.logger.info("New game is begun")
        
        if self.dependencies_ok:    
            self.sound_num = 1
            self.game_sounds.play_sound(self.sound_num)
            
class Players:
    def __init__(self, logger):
        self.logger = logger
        self.current_player = "X"
        
    def player_toggler(self):
        self.current_player = "O" if self.current_player == "X" else "X"
        if self.logger:
            self.logger.debug(f"Player toggled: {self.current_player}")
        return self.current_player
        
class WinChecker:
    def __init__(self, board):
        self.game_board = board
        
    def is_board_full(self):
        return all([cell != " " for row in self.game_board for cell in row])
        
    def check_win(self):
        for row in range(3):
            if self.game_board[row][0] == self.game_board[row][1] == self.game_board[row][2] != " ":
                return self.game_board[row][0]
                
        for col in range(3):
            if self.game_board[0][col] == self.game_board[1][col] == self.game_board[2][col] != " ":
                return self.game_board[0][col]
                
        if self.game_board[0][0] == self.game_board[1][1] == self.game_board[2][2] != " ":
            return self.game_board[0][0]
            
        elif self.game_board[0][2] == self.game_board[1][1] == self.game_board[2][0] != " ":
            return self.game_board[0][2]
        return None
        
class CheckDependencies:
    def __init__(self, logger):
        self.logger = logger
        self.error_msg = " "
        self.mixer = None
        self.dependencies_ok = False
        
        self.check_dependencies()
        
    def check_dependencies(self):
        try:
            import pygame.mixer as mixer
            mixer.init()
            self.mixer = mixer
            self.dependencies_ok = True
        except ModuleNotFoundError:
            self.error_msg = "Pygame not found"
            self.dependencies_ok = False
            if self.logger:
                self.logger.error("Pygame library is missing. Please install it via: pip install pygame")
        except Exception as e:
            self.dependencies_ok = False
            if self.logger:
                self.logger.error(f"Error: {e}")
            self.error_msg = f"Error: {e}"
       
    def get_mixer(self):     
        return self.mixer
        
    def get_message(self):
        return self.error_msg
        
    def get_result(self):
        return self.dependencies_ok
        
class SoundEngine:
    def __init__(self, logger, mixer):
        self.logger = logger
        self.mixer = mixer
        
        self.sounds = {
            0: "YarosXO_click_button.mp3",
            1: "YarosXO_reset_game.mp3",
            2: "YarosXO_game_win.mp3",
            3: "YarosXO_game_over.mp3",
            4: "YarosXO_game_limit.mp3"
        }
        
    def play_sound(self, sound_num):
        try:
            if sound_num in self.sounds:
                sound = self.sounds[sound_num]
                if os.path.exists(sound):
                    self.mixer.music.load(sound)
                    self.mixer.music.play()
                    if self.logger:
                        self.logger.info(f"Sound {sound} is played")
                    return True
                else:
                    if self.logger:
                        self.logger.error(f"Sound {sound} not found")
                    return False
            else:
                if self.logger:
                    self.logger.error(f"{sound_num} not in {self.sounds}")
                return False
        except Exception as e:
            if self.logger:
                self.logger.error(f"Play error: {e}")
            return False