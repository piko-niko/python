name = input("what is your name? ")
hours = int(input("how many hours did you work? ")) 

if hours <0:
    print("you can not work negative hours")

elif hours == 0:
    print(f"you did not work you loser")
else:
    if hours>40:
        work = 40 * 14 + (hours - 40) * 21
    
    else:
        work = hours * 14
    print(f"{name} worked {hours} hours and got paid - {work} euros")
