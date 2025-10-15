import matplotlib.pyplot as plt
import serial
import csv
import pandas as pd
import datetime
import time


events = {}
date = datetime.datetime.now().date()

def dataRecords(events):
    try:
        logLine = []
        with open("Activity_tracker.csv", 'a', encoding='UTF8', newline='') as f:
            # create the csv writer
            writer = csv.writer(f)
            for i in events:
                logLine.append(date)
                logLine.append(i)
                logLine.append(events[i])
                writer.writerow(logLine)
                logLine = []
           
    except IOError:
        print("Could not log results! Please close Excel.")
    time.sleep(1)
    menu()
        
def tracker():
    try:
        print("Please log your activities on your microbit")
        ser = serial.Serial()
        ser.baudrate = 115200
        ser.port = 'COM4'
        ser.open()

        events = {}
        date = datetime.datetime.now().date()
        while True:
            data = str(ser.readline())
            data = data.replace("b", "")
            data = data.replace("'", "")
            data = data.replace(" ", "")
            data = data.replace("\\r\\n", "")
            data = list(data.split(","))

            print(data)
            
            if "A" in data:
                events["School"] = data[data.index("A")+1]
            else:
                events["School"] = '00'
            if "B" in data:
                events["Basketball"] = data[data.index("B")+1]
            else:
                events["Basketball"] = '00'
            if "C" in data:
                events["Chill"] = data[data.index("C")+1]
            else:
                events["Chill"] = '00'
            if "R" in data:
                events["Reading"] = data[data.index("R")+1]
            else:
                events["Reading"] = '00'
            if "S" in data:
                events["Study"] = data[data.index("S")+1]
            else:
                events["Study"] = '00'
            if "W" in data:
                events["Walk"] = data[data.index("W")+1]
            else:
                events["Walk"] = '00'
            if "F" in data:
                events["Feeling"] = data[data.index("F")+1]
           
            dataRecords(events)
            print(events)
        ser.close()
    except:
        print("Error. Please try again")

        
def graphDate():
    meh = False
    sad = False
    happy = False
    data = pd.read_csv('Activity_tracker.csv')
    
    # Extract unique dates from the 'Date' column
    unique_dates = data['Date'].unique()
    
    # Display the list of unique dates to the user
    for index, date in enumerate(unique_dates, 1):
        print(f"{index}. {date}")
    
    # Prompt the user to select a date from the list
    selected_date_index = int(input("Enter the index of the date you want to select: ")) - 1
    selected_date = unique_dates[selected_date_index]
    
    columns = ['Events', 'Time', 'Date']  # Include Date column
    selected_data = data[data['Date'] == selected_date]

    events = {}
    emo = {}

    # Filter data based on selected date
    for index, row in selected_data.iterrows():
        key = row['Events']
        if key == 'Feeling':
            key = row ['Date']
            value = row['Time']
            emo[key] = [value]
            if value == 'Meh':
                meh = True
            elif value == 'Sad':
                sad = True
            elif value == 'Happy':
                happy = True 
            
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")   
            print(f"Feeling on {selected_date}: {value}")
            continue           
            

        value = int(row['Time'])  # Convert time value to integer


        if key in events:
            events[key].append(value)
        else:
            events[key] = [value]

    # Calculate total time for each event
    for event, values in events.items():
        total_time = sum(values)
        print(f"Total time for {event}: {total_time} minutes")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    # Create the pie chart
    colors = ['RebeccaPurple', 'Indigo', 'MediumSlateBlue', 'SteelBlue', 'MediumBlue', 'MidnightBlue']
    total_all_events = sum([sum(values) for values in events.values()])
    labels = [f'{event} - {sum(values) / total_all_events * 100:.2f}%' for event, values in events.items()]
    sizes = [sum(values) / total_all_events for values in events.values()]
    print("")
    if total_all_events >420:
        print('''You logged more than 7 hours on this day.
>Repeated occurrences may cause you to experience burnout, leading to not only more stress but also physical symptoms.
>Try to spread your acedemic and physical work out over multiple days to prevent this.''')
    elif total_all_events < 240:
        print('''You logged less than 4 hours on this day.
Make sure that you do a little bit of something everyday to prevent boredom or feeling unproductive.''')
    else:
        print('''You logged between 4 and 7 hours this day!
If you are accomplishing all you need to in this time keep it up!''')
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")
    fig, ax = plt.subplots()
    ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140, colors=colors)
    ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle

    plt.title(f"Total Activity Time for {selected_date}")  # Add a title to the chart
    plt.show()
    if happy == True:
        print("You're doing great. Keep it up!!")
        
    elif meh == True:
        print("You are a bit down. Lets check your schedule and see if we can find a solution.")
                # Combine total time of  specific events
        event1 = 'School'  # Specify the events
        event2 = 'Study'
        event3 = 'Basketball'
        event4 = 'Walk' 
        event5 = 'Chill'
        event6 = 'Reading'
        print("")
        if event1 in events and event2 in events:
            academics = sum(events[event1]) + sum(events[event2])
            print(f"Academics ({event1} and {event2}): {academics} minutes")
            print("")
        if event3 in events and event4 in events:
            exercise = sum(events[event3]) + sum(events[event4])
            print(f"Exercise ({event3} and {event4}): {exercise} minutes")
            print("")
        if event5 in events and event6 in events:
            relaxation = sum(events[event5]) + sum(events[event6])
            print(f"Relaxation ({event5} and {event6}): {relaxation} minutes")
            print("")
        if academics > 100 and relaxation < 60:
            print("You are working very hard. Try to do something different for a while.")
        elif exercise >100 and  relaxation < 60:
            print("You are training a lot. Take a break")
        elif academics < 60 and exercise < 60:
            print('''You may be feeling underproductive. Try and do some work or go for a walk.
            Remember that physical activity can help improve your mental health and reduce stress.''')
        else:
            print("You may just be feeling down today.Try to get a good nights sleep and start fresh tomorrow")
            
    elif sad == True:
        print("You seem to be feeling down. Lets check your schedule and see if we can help you.")
                # Combine total time of  specific events
        event1 = 'School'  # Specify the events
        event2 = 'Study'
        event3 = 'Basketball'
        event4 = 'Walk' 
        event5 = 'Chill'
        event6 = 'Reading'
        time.sleep(1.5)
        print("")
        if event1 in events and event2 in events:
            academics = sum(events[event1]) + sum(events[event2])
            print(f">Academics ({event1} and {event2}): {academics} minutes")
        if event3 in events and event4 in events:
            exercise = sum(events[event3]) + sum(events[event4])
            print(f">Exercise ({event3} and {event4}): {exercise} minutes")
        if event5 in events and event6 in events:
            relaxation = sum(events[event5]) + sum(events[event6])
            print(f">Relaxation ({event5} and {event6}): {relaxation} minutes")
        print("")
            
        if academics > 120 and exercise <30:
            print('''>You haven't done much exercise.
    Go for a walk and get some fresh air.
    Remember that exercise can reduce stress and improve mental health''')
        elif exercise >100 and  academics >100 :
            print(">You have done a lot today. Take a break to relax and resume tomorrow.")
        elif academics < 60 and exercise < 60 and chill >60:
            print(">You may be feeling underproductive. Try and do some work or go for a walk.")
        else:
            print(">You may just be feeling down today.Try to do something you enjoy, get a good nights sleep, and start fresh tomorrow")
    elif happy == True:
        print("You were feeling good! Keep it up.")
        time.sleep(3)
        menu()
              
    
def graphAll():    
    data = pd.read_csv('Activity_tracker.csv')
    columns = ['Events', 'Time']
    selected_data = data[columns]

    events = {}
    for index, row in data.iterrows():
        key = row['Events']
        
        # Skip the 'feeling' key and value
        if key == 'Feeling':
            continue

        value = int(row['Time'])  # Convert time value to integer
        
        if key in events:
            events[key].append(value)
        else:
            events[key] = [value]

    # Calculate total time for each event
    for event, values in events.items():
        total_time = sum(values)
        print(f"Total time for {event}: {total_time} minutes")#
        colors = ['RebeccaPurple', 'Indigo', 'MediumSlateBlue', 'SteelBlue', 'MediumBlue', 'MidnightBlue']
#    total_all_events = sum([sum(values) for values in events.values()])
    # Assuming you have the 'events' dictionary where the total time for each event is stored

    # Calculate the total time for all events
    total_all_events = sum([sum(times) for times in events.values()])

    # Get labels and sizes for the pie chart
    labels = [f'{event} - {sum(times) / total_all_events * 100:.2f}%' for event, times in events.items()]
    sizes = [sum(times) / total_all_events for times in events.values()]

    # Create the pie chart
    fig, ax = plt.subplots()
    ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140,colors=colors)
    ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle

    plt.title("Total Activity Time")  # Add a title to the chart
    plt.show()
    time.sleep(3)
    menu()
    
def whatif():
    wwi = int(input('''Which 'What if' question would you like to run?
1)'What If' One: Procrastination
2)'What If' Two: Confidence
>'''))
    if wwi == 1:
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("You have been given an assignment due in 3 days from your teacher that will take you 3 hours(180 minutes) to complete. ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

        assignment_time = 180
        dayone = int(input("How long will you spend on it on the first day?(minutes)>"))
        print("")
        percentage1 = (dayone / assignment_time) * 100
        percentage1 = round(percentage1,2)
        print("Day 1:")
        if percentage1 == 0:
            print("You haven't done any of the work yet.You are not worried about the work.")
        if dayone <30 :
            print(f"You have only done {percentage1}% of the work, but its only the first day so you are still relaxed.")
        elif dayone >29 and dayone <61:
            print(f"You have done {percentage1}% of the work, you're feeling productive.")
        elif dayone > 60:
            print(f"You have done {percentage1}% already.You are confident that you can get it finished on time.")
        print("")
        time.sleep(1)
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        assignment_time = assignment_time - dayone
        print(f"You will have {assignment_time} minutes remaining")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("")
        time.sleep(1)
        daytwo = int(input("How long will you spend on it on the second day?(minutes)>"))
        print("")
        percentage2 = (daytwo/ 180) * 100
        percentage2 = round(percentage2,2)
        percentage3 = 100-((dayone+daytwo)/ 180) * 100
        percentage3 = round(percentage3,2)
        assignment_time = assignment_time - daytwo
        
        print("Day 2:")
        if percentage2 == 0 and percentage1 ==0:
            print("You still haven't started your work. You will have a lot of work to do on day three. ")
            print("")
        if daytwo < 30 and dayone <90:
            print(f'''You have only done {percentage2}% on day two.
You will have to do a lot of work tomorrow and won't have time to socialise.''')
            print("")
        elif daytwo <61:
            print(f'''You have done {percentage2}% of the work on day two, you're feeling productive.''')
            print("")
        elif daytwo > 60:
            print(f'''You have done {percentage2}% on day two.
You are confident that you can get it finished on time and still spend time with your friends.''')
            print("")
        
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        time.sleep(3)
        print("Day 3:")
        if assignment_time <61:
            print(f"You have managed your time well and have {percentage3}% left to complete.You can relax and not worry")
        elif assignment_time >60 and assignment_time < 120:
            print(f"You have around {percentage3}% left to complete. You feel pressure but its doable")
        elif assignment_time > 119 and assignment_time <150:
            print(f"You have {percentage3}% of your work left to do.You are freaking out but you must get all the work completed.")
        elif assignment_time >149 :
            print (f'''You have {percentage3}% of your work to complete!
You are stressed out. This will lead to headaches making it harder to accomplish your work.''')
        elif assignment_time == 180:
            print(f'''You still have not started your work.
You will have to stay up late to get it done. This will result in low sleep, reducing your energy, and in headaches''')
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        time.sleep(3)
        menu()
        
    elif wwi == 2:
        print("How does your confidence in a skill/activity effect your productivity")
        confidence = {"School":{"Maths":0,
                                "English":0,
                                "History":0,
                                "Biology":0,
                                "Chemistry":0,
                                "French":0
                                },
                      "Basketball":{"Ball Handling":0,
                                    "Shooting":0,
                                    "Defence":0}
                      }
        opt = int(input('''Do you want to:
1) Add a subject/skill to the list
2)Change your confidence numbers for each subject/skill
>'''))
        if opt == 1:
            category = input("School or Basketball: ").title()
            new_key = input("Enter the subject/skill: ").title()
            new_value = 0

            # Check if the category provided by the user exists in the nested dictionary
            if category in confidence:
                confidence[category][new_key] = new_value
                print("New subject/skill added successfully.")
                opt = 2
            else:
                print("Category does not exist in the nested dictionary.")
                    # Loop through the nested dictionary and change the values of each key
        elif opt == 2:
            for key, nested_value in confidence.items():
                for nested_key in nested_value:
                    check = False        # Change the value of each key
                    while check == False:
                        new_value = int(input(f'''How confident are you in {nested_key} on a scale from 1-10?(5 being confident)
> '''))
                        if new_value >= 1 and new_value <= 10:
                            check = True
                        else:
                            print("You seem to have entered a number outside the range. Please try again")
                            check = False
                    confidence[key][nested_key] = new_value
                    productivity_percentage = (new_value / 5) * 100
                # Check if the new value is between 3 and 7
                    if key == "School":
                        print("")
                        if new_value < 3:
                            print(f'''You are unsure in {nested_key}. This may hinder your productivity.
You are likely to be around {productivity_percentage}% productive while doing {nested_key}.
This may make it more difficult to do work in this subject.
Work in small bursts and take breaks to avoid unneccessary stress.''')
                        elif 3 <= new_value < 5:
                            print(f'''You are moderately confident in {nested_key}. This may marginally lower your productivity.
You are likely to be around {productivity_percentage}% productive while doing {nested_key}.
Take your time and don't worry if you are feeling a little slow-working.
Relax, take a break and try again to avoid unneeded stress. ''')
                        elif new_value == 5:
                            print(f'''You are confident in {nested_key}. You should be at 100% productivity.
Remember to eat well before studying to help you concentrate.''')
                        elif 5< new_value <= 7:
                            print(f'''You are confident in {nested_key}. This may boost your productivity.
You are likely to be {productivity_percentage}% productive while doing {nested_key}.
Make sure to drink water while you study to avoid dehydration leading to headaches that may make it harder to concentrate.''')
                        elif new_value > 7:
                            print(f'''You are very confident in {nested_key}. This will boost your productivity.
You are likely to be {productivity_percentage}% productive while doing {nested_key}.
You should still be careful not to overwork yourself as this can lead to fatigue and low energy.''')
                            
                        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                        time.sleep(1.5)
                            
                            
                    elif key == "Basketball":
                        if new_value < 3:
                            print(f'''You are unsure in {nested_key}. This may hinder your productivity.
        You are likely to be around {productivity_percentage}% productive while doing {nested_key}.
        This may make it more difficult to practice this skill.
        Train in small bursts and take breaks to avoid unneccessary stress.''')
                            print("")
                        elif 3 <= new_value < 5:
                            print(f'''You are moderately confident in {nested_key}. This may marginally lower your productivity.
        You are likely to be around {productivity_percentage}% productive while doing {nested_key}.
        Take your time and don't worry if you feel like you aren't making much progress.
        Practice makes perfect. Relax, take a break and try again to avoid unneeded stress. ''')
                            print("")
                        elif new_value == 5:
                            print(f'''You are confident in {nested_key}. You should be at 100% productivity.
        Remember to eat well before training to ensure you have enough energy.''')
                            print("")
                        elif 5< new_value <= 7:
                            print(f'''You are confident in {nested_key}. This may boost your productivity.
        You are likely to be {productivity_percentage}% productive while doing {nested_key}.
        Make sure to drink water while you practice to avoid dehydration leading to headaches that may make it harder to progress2.''')
                        elif new_value > 7:
                            print(f'''You are very confident in {nested_key}. This will boost your productivity.
        You are likely to be {productivity_percentage}% productive while doing {nested_key}.
        You should still be careful not to overwork yourself as this can lead to fatigue and low energy.''')
                        time.sleep(1.5)
        menu()
    else:
        print("That doesn't seem to fit the options.Please try again")
        whatif()
    time.sleep(5)
    menu() 
           
def menu():

    print("Welcome to your Activity Tracker!")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("What would you like to do?")
    choice= int(input('''    1) Input data
    2) Display data for specific date
    3) Display overall data
    4) Run 'What if' scenarios
    >'''))
    if choice == 1:
        tracker()
    elif choice == 2:
        graphDate()
    elif choice == 3:
        graphAll()
    elif choice == 4:
        whatif()
    else :
        print("That doesnt seem to be in the options. Please try again.")
        menu()
        
menu()    