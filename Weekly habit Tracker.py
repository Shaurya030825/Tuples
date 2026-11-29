habit_info= ("Learning", 7, True, 20.7)
weekly_habits= (1,0,1,1,0,1,1)
print(habit_info)
print(weekly_habits)

print("No. of days:", len(weekly_habits))

print("Day 1:", weekly_habits[0])
print("Day 4:", weekly_habits[3])

first_three_days= weekly_habits[0:3]
print("The first three days status:", first_three_days)

weekend_days=  weekly_habits[5:7]
print("Weekend status:",weekend_days)

weekly_habits= weekly_habits + (1,)
print("Adding one more day:", weekly_habits)

completed= weekly_habits.count(1)
missed= weekly_habits.count(0)

print("Completetd Days:", completed)
print("Incomplete DAys:", missed)

done=0
not_done= 0

for i in range(0, len(weekly_habits)):
    if weekly_habits[i]==1:
        done+=1
    else:
        not_done= not_done+1

if done>not_done:
    print("Great habit progress!")
else:
    print("Try to be more consistent!")

print("")
print("===WEEKLY HABIT TRACKER===")
print("Habit name:", habit_info)
print("Weekly Record:", weekly_habits)
print("Completed:", done)
print("Incompleted:", not_done)
print("===============================================")