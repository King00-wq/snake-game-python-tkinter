from tkinter import *
import random 

class Snake:
    def __init__(self,canvas):
        #snake
        self.direction_list=["Right","Left","Up","Down"]
        self.direction = random.choice(self.direction_list)
        self.next_direction = self.direction
        self.canvas = canvas
        self.height=50
        self.width=78
        self.cell_size = 10
        self.snake_x = random.randint(0, self.width - 1)
        self.snake_y = random.randint(0, self.height - 1)
        self.snake_body=[(self.snake_x,self.snake_y)]
        self.snake_alive=True
        #food
        self.make_food()
        self.score=0

    def make_food(self):
            while True:
                self.food_x = random.randint(0, self.width - 1)
                self.food_y = random.randint(0, self.height - 1)
                if (self.food_x,self.food_y) not in self.snake_body:
                    break
            self.food_x1=self.food_x*self.cell_size
            self.food_y1 = self.food_y * self.cell_size
            self.food_x2 = self.food_x1 + self.cell_size
            self.food_y2 = self.food_y1 + self.cell_size
            self.food_block=self.canvas.create_rectangle(self.food_x1,self.food_y1,self.food_x2,self.food_y2,fill="yellow")


    def set_direction(self,new_direction):
        self.direction = self.next_direction
        if self.next_direction == "Left" and new_direction == "Right":
            return
        if self.next_direction == "Right" and new_direction == "Left":
            return
        if self.next_direction == "Up" and new_direction == "Down":
            return
        if self.next_direction == "Down" and new_direction == "Up":
            return
        self.next_direction=new_direction

    def snake_move(self):
        self.direction = self.next_direction
        self.head_x, self.head_y=self.snake_body[0]

        if self.direction == "Right":
            self.new_head=(self.head_x+1,self.head_y)
        elif self.direction == "Left":
            self.new_head=(self.head_x-1,self.head_y)
        elif self.direction == "Up":
            self.new_head=(self.head_x,self.head_y-1)
        elif self.direction == "Down":
            self.new_head=(self.head_x,self.head_y+1)
        
        #wall collison
        if self.new_head[0]<0 or self.new_head[1]<0 or self.new_head[0]>=self.width or self.new_head[1]>=self.height:
            self.snake_alive=False

        #self collision
        if self.new_head in self.snake_body[:-1]:
            self.snake_alive=False
        
        #snake grows when eats food
        if self.new_head[0] == self.food_x and self.new_head[1] == self.food_y:
            self.snake_body.insert(0,self.new_head)
        
        else:
            self.snake_body.insert(0,self.new_head)
            self.snake_body.pop()
        
        # if self.head_x == self.food_x and self.head_y == self.food_y:
        #     self.snake_body.insert(0,self.new_head)


    def draw_snake(self):
        self.canvas.delete("snake")

        for self.snake_x, self.snake_y in self.snake_body:
            self.snake_x1 = self.snake_x * self.cell_size
            self.snake_y1 = self.snake_y * self.cell_size
            self.snake_x2 = self.snake_x1 + self.cell_size
            self.snake_y2 = self.snake_y1 + self.cell_size

            self.canvas.create_rectangle(self.snake_x1, self.snake_y1, self.snake_x2, self.snake_y2,fill="green",tags="snake")
    
    def food_delete(self):
        self.canvas.delete(self.food_block)

    def food_spwan(self):

        if self.new_head[0] == self.food_x and self.new_head[1] == self.food_y:
            self.food_delete()
            self.make_food()
            self.score+=1
