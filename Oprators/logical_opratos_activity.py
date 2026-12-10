print("Welcome to your activitys calculator!\nCan you please answer a few quetions?")


day = input("Can you tell me what day it is right now?: ").strip().capitalize()
weather = input("Can you tell me how the weather outside is for you right now? Rainy? Sunny? Cold?: ").strip().capitalize()
homework = input("Can you tell me if you done your homework? yes/no: ").strip().capitalize()

print (f"Today is {day}!")

if day in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday"):
     print("Its a school day so focus!")
elif day in ("Friday"):
    print("Final day of school for the week!")
else:
    print("Its a weekend so dont stress yourslef.")


if weather == ("Rainy") and not (homework == "yes"):
     print("Best for you to stay at home and do your homework!")
elif weather == ("Sunny") and (homework == "yes") and not (day in ("Saturday", "Sunday")):
    print("Good job doing your homework Its the best day to go to school!")
else:
    print("Go outside and have fun!")



print()
print()
print()