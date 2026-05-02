from tkinter import *
from snake import Snake
import os
import json

class Game(Tk):

    def __init__(self):
        super().__init__()
        self.title("Snake Game")
        self.iconbitmap("static/snake_game.ico")
        self.minsize(400,200)
        self.geometry('800x600')
        self.configure(background="black")
        self.game_running=False
        self.current_score=0
        self.high_score=self.load_high_score()

    def load_high_score(self):
        if not os.path.exists("high_score.json"):
            with open ("high_score.json","w") as f:
                json.dump({"high_score":0},f)

        with open ("high_score.json","r") as f:
            data = json.load(f)

        return data["high_score"]    
    
    def save_high_score(self,score):
        with open("high_score.json","w")as f:
            json.dump({"high_score":score},f)
                
    # def setup_login_page(self):
    #     # Login page
    #     self.login_frame=Frame(self,bg="black")
    #     self.username_label=Label(self.login_frame,text="Enter Username",fg="white", bg="black")
    #     self.username_label.pack()
    #     self.username_input=Entry(self.login_frame)
    #     self.username_input.pack(pady=5)
    #     self.Login_button=Button(self.login_frame,text="Login",command=self.login_action)
    #     self.Login_button.pack(pady=5)
    #     self.login_frame.pack()
    #     self.current_score=0
    
    def setup_home_page(self):
        # game start page
        self.game_start_frame=Frame(self,bg="black")
        self.username_label=Label(self.game_start_frame,text="WELCOME!!!",fg="green",bg="black")
        self.username_label.pack(pady=10)
        self.top_score=Label(self.game_start_frame,text=f"High Score: {self.high_score}",fg="green",bg="black")
        self.top_score.pack(pady=10)
        self.start_game_button=Button(self.game_start_frame,text="START",command=self.show_game)
        self.start_game_button.pack()
        # self.log_out_button=Button(self.game_start_frame,text="Log-out",command=self.show_login_page)
        # self.log_out_button.pack()
        self.game_start_frame.pack()

    def setup_game(self):
        #game page
        self.direction = "Right"
        self.game_frame=Frame(self,bg="black")
        self.title_game=Label(self.game_frame,text="Snake Game",fg="green",bg="black")
        self.title_game.pack()
        self.high_score_lable=Label(self.game_frame,text=f"High score: {self.high_score}",fg="green",bg="black")
        self.high_score_lable.pack()
        self.current_score_lable=Label(self.game_frame,text=f"Current Score: {self.current_score}",fg="green",bg="black")
        self.current_score_lable.pack()
        self.canvas=Canvas(self.game_frame,width=780,height=500,bg="grey")
        self.canvas.pack()
        self.exit_button=Button(self.game_frame,text="EXIT",command=self.show_home_page)
        self.exit_button.pack()
        self.game_frame.pack()

    def setup_game_over(self):
        self.game_over_frame=Frame(self,bg="black")
        self.Goodbye=Label(self.game_over_frame,text="GAME OVER !!!",fg="green",bg="black")
        self.Goodbye.pack(pady=5)
        self.high_score_lable=Label(self.game_over_frame,text=f"High score: {self.high_score}",fg="green",bg="black")
        self.high_score_lable.pack(pady=5)
        self.CurrentScore=Label(self.game_over_frame,text=f"{self.current_score}",fg="green",bg="black")
        self.CurrentScore.pack(pady=5)
        self.restart_button=Button(self.game_over_frame,text="RE-START",command=self.game_restart)
        self.restart_button.pack()
        self.game_over_frame.pack()

    # def login_action(self):
    #     self.user_name = self.username_input.get()
    #     self.username_label.config(text=f"WELCOME!!!\n{self.user_name}")
    #     self.show_home_page()

    # def show_login_page(self):
    #     self.game_start_frame.pack_forget()
    #     self.game_frame.pack_forget()
    #     self.game_over_frame.pack_forget()
    #     self.login_frame.pack()

    def show_home_page(self):
        # self.login_frame.pack_forget()
        self.game_frame.pack_forget()
        self.game_over_frame.pack_forget()
        self.game_start_frame.pack()

    def game_restart(self):
        self.game_running = False
        self.show_game()

    def show_game(self):
        self.focus_set()
        # self.login_frame.pack_forget()
        self.game_start_frame.pack_forget()
        self.game_over_frame.pack_forget()

        self.canvas.delete("all")

        self.snake = Snake(self.canvas)

        self.CurrentScore.config(text=f"Score: {self.current_score}")
        self.high_score_lable.config(text=f"High Score: {self.high_score}")
        self.game_frame.pack()
        self.game_movement()

        self.game_running = True
        self.game_loop()


    def show_game_over(self):
        # self.login_frame.pack_forget()
        self.game_start_frame.pack_forget()
        self.game_frame.pack_forget()
        if self.snake.score > self.high_score:
            self.high_score = self.snake.score
            self.save_high_score(self.high_score)
        self.high_score_lable.config(text=f"High Score: {self.high_score}")
        self.CurrentScore.config(text=f"Score: {self.current_score}")
        self.game_over_frame.pack()

    def game_movement(self):
        self.bind("<Right>", lambda e: self.snake.set_direction("Right"))
        self.bind("<Left>", lambda e: self.snake.set_direction("Left"))
        self.bind("<Up>", lambda e: self.snake.set_direction("Up"))
        self.bind("<Down>", lambda e: self.snake.set_direction("Down"))

    def setup(self):
        #build the frames
        # self.setup_login_page()
        self.setup_home_page()
        self.setup_game()
        self.setup_game_over()
        self.show_home_page()

    def game_loop(self):
        if not self.game_running:
            return
        
        if not self.snake.snake_alive:
            self.current_score = self.snake.score
            self.show_game_over()
            self.save_high_score()
            return #Game over
        
        self.current_score=self.snake.score
        self.current_score_lable.config(text=str(self.current_score))
        self.snake.snake_move()
        self.snake.draw_snake()
        self.after(100, self.game_loop)
        self.snake.food_spwan()

snake=Game()
snake.setup()
snake.mainloop()