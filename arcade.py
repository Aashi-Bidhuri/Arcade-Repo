import random
import json
#with open('game_list.json', 'r', encoding='utf-8') as file:
#    game_list = json.load(file)
#with open('game_categories.json', 'r', encoding='utf-8') as file:
#    game_categories = json.load(file)



def line_break(p_times_repeated):
    for i in range(p_times_repeated):
        print("")
def upper_break():
    line_break(1)
    print("- - - - -")
def lower_break():
    print("- - - - -")
    line_break(1)



def define_game_categories():
    line_break(1)
    term_needed = input("Which descriptor do you need help with? ")
    v_record = ""
    done = False
    for key in game_categories:
        if term_needed.title() == key:
            v_record = key
            done = True
    if done:
        print(game_categories[v_record])
    else:
        print("Category not found.")
    line_break(1)

def store_game():
    upper_break()
    game_information_list = []
    game_name = input("What is the name of this game? ")
    exist = False
    for key in game_list:
        if game_name.lower() == game_list[key][0].lower():
            exist = True
    if exist:
        print("Sorry, game already exists in the database---you cannot overwrite the entry.")
        lower_break()
        return
    game_information_list.append(game_name)
    done = False
    while not done:
        try: 
            game_user_rating = float(input("How much is this game rated out of 5? "))
            if float(game_user_rating) <= 5 and int(game_user_rating) >= 0:
                done = True
                game_information_list.append(str(game_user_rating) + "/5")
            if not done:
                print("Not a valid rating.")        
        except:
            print("Not a valid rating.")
    done = False
    while not done:
        try:
            game_cost = float(input("What is the cost of this game (enter '0' if free): $"))
            if game_cost >= 0:
                game_information_list.append(game_cost)
                done = True
            else:
                print("Not a valid cost.")
        except:
            print("Not a valid cost.")
    done = False
    while not done:
        game_format = input("What is the format of your game (digital or physical)? ")
        if game_format.lower() == "digital":
            done = True, game_information_list.append("digital")
        if game_format.lower() == "physical":
            done = True, game_information_list.append("physical")
        if not done:
            print("Not a valid format.")  
    line_break(2)
    print("The following is a list of categories you can assign to this game. You must choose at least two to store your game.\n" + (", ".join(game_categories)) + "\n""Enter 'help' if you need a definition/example, and 'done' when you are finished.\n")
    done = False
    while not done:
        chosen_game_categories = input("Enter an item which describes this game: ")
        if chosen_game_categories.lower() == "help":
            define_game_categories()
        elif chosen_game_categories.lower() == "done":
            if len(game_information_list) >= 6:
                done = True
            else:
                print ("You have not entered at least two categories.")
                line_break(1)
        else:
            found = False
            for key in game_categories:
                if chosen_game_categories.lower() == key.lower():
                    game_information_list.append(chosen_game_categories.lower())
                    found = True
            if not found:
                print("Not a valid game category.")
    line_break(1)
    print("You have entered the following details about " + game_name + ": ")
    print(game_information_list[0] + " is a game that is " + game_information_list[3] + ". It costs $" + str(game_information_list[2]) + " and you have rated it " + game_information_list[1] + ". " + game_information_list[0] + " is a(n) " + (", ".join(game_information_list[4:(len(game_information_list) - 1)])) + " and " + game_information_list[(len(game_information_list) -1)] + " game.")
    line_break(1)
    add_game = input("Would you like to add this game to the database? ")
    if add_game.lower() == "yes":
        new_num = str(len(game_list) - 1)
        game_list[new_num] = game_information_list

        print("Game added!")
        lower_break()
    else:
        print("Entry discarded.")
        lower_break()

def generate_random_recommendation():
    upper_break()
    random_game = str(random.randint(0, len(game_list) - 1))
    print("You have been recommended... " + game_list[random_game][0] + "!\nThis is a " + game_list[random_game][3] + " game which costs $" + str(game_list[random_game][2]) + ", and is a(n) " + (", ").join(game_list[random_game][4:(len(game_list[random_game]) - 1)]) + " and " + game_list[random_game][len(game_list[random_game]) - 1] + " game! It is rated " + game_list[random_game][1] + ".")
    lower_break()

def generate_specific_recommendation(p_num_recs):
    upper_break()
    try:
        possible_recs = []
        v_rec_constraint = input("Would you like a recommendation based on cost, format, or a quality? ")
        if v_rec_constraint.lower() == "cost":
            v_rec_constraint_cost = float(input("What is the largest amount of money you'd like your recommendation to cost ('0.0' if free)? "))
            for key in game_list:
                if float(game_list[key][2]) <= v_rec_constraint_cost:
                    possible_recs.append(game_list[key])
            if len(possible_recs) < p_num_recs:
                print("Error: database has only " + str(len(possible_recs)) + " games which match that description. Recommending all avalible matches...")
                p_num_recs = len(possible_recs)
            line_break(1)
            for i in range(p_num_recs):
                random_rec = random.randint(0, len(possible_recs) - 1)
                line_break(1)
                print("You have been recommended... " + possible_recs[random_rec][0] + "!\nThis is a " + possible_recs[random_rec][3] + " game which costs $" + str(possible_recs[random_rec][2]) + ", and is a(n) " + (", ").join(possible_recs[random_rec][4:(len(possible_recs[random_rec]) - 1)]) + " and " + possible_recs[random_rec][len(possible_recs[random_rec]) - 1] + " game! It is rated " + possible_recs[random_rec][1] + ".")
                possible_recs.pop(random_rec)
        elif v_rec_constraint.lower() == "format":
            v_rec_constraint_format = input("Would you like your game to be physical or digital? ")
            if v_rec_constraint_format.lower() == "physical":
                for key in game_list:
                    if game_list[key][3] == "physical":
                        possible_recs.append(game_list[key])
                if len(possible_recs) < p_num_recs:
                    print("Sorry, the database has only " + str(len(possible_recs)) + " games which match that description. Recommending all avalible matches.")
                    p_num_recs = len(possible_recs)            
                for i in range(p_num_recs):
                    random_rec = random.randint(0, len(possible_recs) - 1)
                    line_break(1)
                    print("You have been recommended... " + possible_recs[random_rec][0] + "!\nThis is a " + possible_recs[random_rec][3] + " game which costs $" + str(possible_recs[random_rec][2]) + ", and is a(n) " + (", ").join(possible_recs[random_rec][4:(len(possible_recs[random_rec]) - 1)]) + " and " + possible_recs[random_rec][len(possible_recs[random_rec]) - 1] + " game! It is rated " + possible_recs[random_rec][1] + ".")
                    possible_recs.pop(random_rec)
            else:
                for key in game_list:
                    if game_list[key][3] == "digital":
                        possible_recs.append(game_list[key])
                if len(possible_recs) < p_num_recs:
                    print("Sorry, the database has only " + str(len(possible_recs)) + " games which match that description. Recommending all avalible matches.")
                    p_num_recs = len(possible_recs)
                for i in range (p_num_recs):
                        random_rec = random.randint(0, len(possible_recs) - 1)
                        line_break(1)
                        print("You have been recommended... " + possible_recs[random_rec][0] + "!\nThis is a " + possible_recs[random_rec][3] + " game which costs $" + str(possible_recs[random_rec][2]) + ", and is a(n) " + (", ").join(possible_recs[random_rec][4:(len(possible_recs[random_rec]) - 1)]) + " and " + possible_recs[random_rec][len(possible_recs[random_rec]) - 1] + " game! It is rated " + possible_recs[random_rec][1] + ".")
                        possible_recs.pop(random_rec)   
        elif v_rec_constraint.lower() == "quality":
            line_break(1)
            print("Here is the full list of qualities avalible:")
            print(", ".join(game_categories))
            line_break(1)
            done = False
            while not done:
                v_rec_constraint_quality = input("Enter 'help' if you need a definition/example.\nWhat quality would you like your game to have? ")
                if v_rec_constraint_quality.lower() == "help":
                    define_game_categories()
                else:    
                    done = True
            v_rec_constraint_quality = v_rec_constraint_quality.lower()
            for key in game_list:
                if v_rec_constraint_quality in game_list[key]:
                    possible_recs.append(game_list[key])
            if len(possible_recs) < p_num_recs:
                print("Sorry, the database has only " + str(len(possible_recs)) + " games which match that description. Recommending all avalible matches.")
                p_num_recs = len(possible_recs)
            for i in range (p_num_recs):
                random_rec = random.randint(0, len(possible_recs) - 1)
                line_break(1)
                print("You have been recommended... " + possible_recs[random_rec][0] + "!\nThis is a " + possible_recs[random_rec][3] + " game which costs $" + str(possible_recs[random_rec][2]) + ", and is a(n) " + (", ").join(possible_recs[random_rec][4:(len(possible_recs[random_rec]) - 1)]) + " and " + possible_recs[random_rec][len(possible_recs[random_rec]) - 1] + " game! It is rated " + possible_recs[random_rec][1] + ".")
                possible_recs.pop(random_rec)
        else:
            print("Sorry, the database cannot give you a recommendation based on that.")
    except:
        print("An unknown error occured.")
    lower_break()

def search_database():
    upper_break()
    found = False
    v_search_name = input("What is the title you'd like to search for? ")
    for key in game_list:
        if v_search_name.lower() == (game_list[key][0]).lower():
            found = True
            search_learn =  input("This title exists in the database! Would you like to know about this game? ")
            if search_learn.lower() == "yes":
                print(game_list[key][0] + " is a " + game_list[key][3] + " game which costs $" + str(game_list[key][2]) + ", and is a(n) " + (", ").join(game_list[key][4:(len(game_list[key]) - 1)]) + " and " + game_list[key][len(game_list[key]) - 1] + " game! It is rated " + game_list[key][1] + ".")
    if not found:
        print("Sorry, that game does not exist in the database yet.")     
    lower_break()



print("WELCOME TO: The Game Database!")
line_break(1)
print("We collect information about games, which allows us to:\n• stay up-to-date on the coolest games\n• recommend games to players based on their interests\n• store information about a user's favorite and least favorite games")
line_break(2)
finished = False
while not finished:
    print("What would you like to do today?\n1: Store game information\n2: Get a game recommendation (random)\n3: Get a game recommendation (interest-based)\n4: Search the database\n5: Exit datbase")
    user_task_choice = input("Enter the desired task number: ")
    if user_task_choice == "1":
        store_game()
        line_break(1)
    elif user_task_choice == "2":
        generate_random_recommendation()
        line_break(1)
    elif user_task_choice == "3":
        try:
            a_num_recs = int(input("How many recommendations would you like? "))
            generate_specific_recommendation(a_num_recs)
        except:
            print("That is not a valid input.")
        line_break(1) 
    elif user_task_choice == "4":
        search_database()
        line_break(1)
    elif user_task_choice == "5":
        finished = True
    else:
        print("That is not an accepted task number.")
        line_break(1)
line_break(2)
print("Thank you for visiting The Game Database!")