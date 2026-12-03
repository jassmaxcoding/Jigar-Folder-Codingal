
print("Welcome to the weather oulfit checker!")

temp = int(input("Can you please tell me the temprature in celcuis today?: "))

if temp < 20:
    oulfit = "Jacket"
    print(f"You will need to wear your {oulfit} because the temprautre is cold.")
else:
    oulfit = "T-Shirt"
    print(f"You will need to wear your {oulfit} because its hot.")

check_wind = input("Can you tell me the speed of the wind? Give it in km/h!: ")
check_wind = int(check_wind)

if check_wind > 30:
    print("Bring a windbreaker because its about to get windy!")
else:
    print("You dont need to bring the windbreaker because its not that windy!")
    
check_rain = input("Can you tell me if its raining or not? (yes/no): ")
check_rain = check_rain.lower()

if check_rain == "yes":
    print("Bring an unmbrealla!")
else:
    print("You dont need to bring an Umbrealla because its not raining!")