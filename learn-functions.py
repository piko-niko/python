def calculate_pay(hours):
    if hours>40:
        return 40 * 14 + (hours - 40) * 21   
    else:
        return hours * 14

def ask_hours(day):
    today = int(input(f"how many hours did you work on {day} ? "))
    while today < 0 or today > 24:
        print("it has to be between 0 and 24")
        today = int(input(f"how many hours did you work on {day} ? "))
    return today
    

name = input("what is your name? ")
days =["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
hours_list = []

for day in days:
    hours_list.append(ask_hours(day))
hours = sum(hours_list)
work = calculate_pay(hours)
print(f"{name} worked {hours} hours and got paid - {work} euros")

       
most = max(hours_list)
most_day= days[hours_list.index(most)]
print(f"your longest day was {most_day}, and you worked {most} hours")
average = hours/len(hours_list)
f_average=round(average, 1)
free_day = hours_list.count(0)
print(f"on average you worked {f_average} hours")
print(f"you had {free_day} days off")

