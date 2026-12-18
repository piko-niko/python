name = input("what is your name? ")

days =["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]

hours = 0                              
for day in days:
    today = int(input(f"how many hours did you work on {day} ? "))   
    while today < 0 or today > 24:
        print("it has to be between 0 and 24")
        today = int(input(f"how many hours did you work on {day} ? ")) 
    hours += today 
    

                    
if hours == 0:
    print("you did not work you loser")
else:
    if hours>40:
        work = 40 * 14 + (hours - 40) * 21
    
    else:
        work = hours * 14
    print(f"{name} worked {hours} hours and got paid - {work} euros")            



