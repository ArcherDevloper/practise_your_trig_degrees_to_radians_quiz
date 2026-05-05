import random
from chart import chart
from chart import options

def get_random_entry(chart):
    entry = random.choice(list(chart.items()))
    return entry

def correct_choice(userchoice, correct_option):
    if userchoice == correct_option:
        return True
    else:
        return False

def get_choices(radian, options, chart):
    option_dictionary = {}
    correct_option = random.choice(options)
    for option in options:
        if not option == correct_option:
            option_dictionary[option] = random.choice(list(chart.values()))
        else:
            option_dictionary[option] = radian
            continue
    return option_dictionary, correct_option

def take_input():
    return input("Choose your option:  ").upper()

def print_choices(option_dictionary):
    for key, value in option_dictionary.items():
        print(f"{key.upper()}) {value}")

def quiz(chart, options):
    print("Practise your trig!")
    pair = get_random_entry(chart)
    degree = pair[0]
    radian = pair[1]
    option_dictionary, correct_option = get_choices(radian, options, chart)
    print(f"Find the Radian of {degree} degrees! \n")
    print_choices(option_dictionary)
    user_choice = take_input()
    if not correct_choice(user_choice, correct_option):
        print(f"WRONG! The correct option was {correct_option}, ({radian})")
    else:
        print("CORRECT!")

while True:
    quiz(chart, options)