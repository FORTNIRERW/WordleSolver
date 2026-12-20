import pyautogui as pa
import win32api
import time
import keyboard
import random
import win32api,win32con

#start by typing crane
letters_list = []
wrong_letters = []
right_letters = []
almost_right_letters = []

data = []
cleaned_data = []
possible_words = []

def check_color_values(x,y,word,increment=70):
    """checks the color values of a certain row
        letters = (letter,correct or not,index)"""
    word = word
    starting_x = x
    increment = increment
    x = x
    y = y
    letter_values = []
    for i,letter in enumerate(word):
        if pa.pixelMatchesColor(x,y,( 83, 141,  78),tolerance=10):
            letter_values.append((letter,"G",i))
        elif pa.pixelMatchesColor(x,y,(181, 159,  59),10):
            letter_values.append((letter,"Y",i))
        elif pa.pixelMatchesColor(x,y,( 58,  58,  60),10):
            letter_values.append((letter,"B",None))
        else:
            print(f"PIXEL COLOR NOT IDENTIFIED Color: {pa.pixel(x,y)}")
        x += increment
    return letter_values
def sort_letters():
    """"""
    global wrong_letters
    global right_letters
    global almost_right_letters
    for rows in letters_list:
        for tuples in rows:
            if tuples[2] == None:
                wrong_letters.append(tuples[0])
            elif tuples[1] == "G":
                print("right letter, right spot")
                right_letters.append((tuples[0],tuples[2]))
            elif tuples[1] == "Y":
                print("right letter, wrong spot")
                almost_right_letters.append((tuples[0],tuples[2]))





def fetch_clean():
    """gets the clean data from file and stores it in\n
        cleaned_data:list"""
    with open("cleaned_data.txt","r") as f:
        for lines in f.readlines():
            data.append(lines)
        for words in data:
            cleaned_data.append(words.replace("\n",""))

            


fetch_clean()

letters_list.append(check_color_values(1279,218,"SPACE",70))
sort_letters()
print(cleaned_data)
print(wrong_letters)
print(right_letters)
print(almost_right_letters)
