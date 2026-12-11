total_chores = 4
print(f"Chores for today: {total_chores}")
original_count = total_chores
completed_count = 0
chore_num = 1
while chore_num <= total_chores:
    if chore_num == 1:
        next_chore = "Make the bed"
    elif chore_num == 2:
        next_chore = "Feed the dog"
    elif chore_num == 3:
        next_chore = "Water the plants."
    else:
        next_chore = "Cook dinner"
    holder = str(input((f"Has chore number {chore_num}, ({next_chore}) been completed?")))
    if holder == "yes" or "Yes":
        completed_count += 1
        chore_num += 1
        print("Well done! Chore completed!")
    elif holder != "yes" or "Yes":
        completed_count = chore_num - 1
    print(f"Chores remaining: {total_chores - completed_count}")
print("Well done on completing your chores!")
print("Demonstrating safe infinite loop: ")
testttrrrr = 0
while testttrrrr < 1:
    print("AHHH INFINITE LOOP!!11!!")
    # To make it safe
    testttrrrr += 0.3334
