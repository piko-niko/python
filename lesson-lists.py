name = input("what is your name? ")
hours_list=[]
days =["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]

free_day=0               
for day in days:
    today = int(input(f"how many hours did you work on {day} ? "))   
    while today < 0 or today > 24:
        print("it has to be between 0 and 24")
        today = int(input(f"how many hours did you work on {day} ? ")) 

    if today==0:
            free_day+=1
    hours_list.append(today)
   
                    
if sum(hours_list) == 0:
    print("you did not work you loser")
else:
    if sum(hours_list)>40:
        work = 40 * 14 + (sum(hours_list) - 40) * 21
    
    else:
        work = sum(hours_list) * 14
    print(f"{name} worked {sum(hours_list)} hours and got paid - {work} euros")



print(hours_list)
most = max(hours_list)
most_day= days[hours_list.index(most)]
print(f"on your longest day was {most_day}, and you worked {most} hours")
average = sum(hours_list)/len(hours_list)
f_average=round(average, 1)
print(f"on average you worked {f_average} hours")
print(f"you had {free_day} days off")