import pyautogui as pa
import win32api
import time
import keyboard
import random
import win32api,win32con
#start by typing crane
def check_color_values(x,y,word,increment=70):
    word = word
    starting_x = x
    increment = increment
    x = x
    y = y
    for i,letter in enumerate(word):
        if pa.pixelMatchesColor(x,y,( 83, 141,  78),tolerance=10):
            print("RIGHT LETTER RIGHT SPOT")
        elif pa.pixelMatchesColor(x,y,(181, 159,  59),10):
            print("RIGHT LETTER WRONG SPOT")
        elif pa.pixelMatchesColor(x,y,( 58,  58,  60),10):
            print("THIS LETTER IS WRONG")
        else:
            print(f"PIXEL COLOR NOT IDENTIFIED Color: {pa.pixel(x,y)}")
        starting_x += increment




def search(starting_x,y_position):

    #take the y position
    #take the starting x
    # check each color 
    #start from the starting x 
    # then





#X: 1198 Y:  658 RGB: (129, 131, 132) light gray
#X: 1279 Y:  218 RGB: ( 83, 141,  78) green
#X: 1382 Y:  220 RGB: ( 58,  58,  60) dark grey
#X: 1279 Y:  356 RGB: (181, 159,  59) yellow
#X: 1269 Y:  172 square 1
#X: 1337 Y:  173  square 2


square_length = 70
row = 1
letter = [("a",True,"GREEN"),("b",True,"YELLOW"),("c",False,"BLACK")]
# ["SLATE", if len()
#  "IRONY",
#  "     ",
#  "     ",
#  "     ",
#  "     ",]



for i in range(5):
    for i in range(6):