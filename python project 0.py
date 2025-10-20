print(Welcome to my computer quiz!)

playing = input(Do you want to play quiz )

# Convert input to lowercase so both 'Yes' and 'yes' work
if playing.lower() != yes
    quit()

print(Okay! Let's Play ))
score = 0  # initialize score

# Question 1
answer = input(What does CPU stand for )
if answer.lower() == central processing unit
    print(Correct!)
    score += 1
else
    print(Incorrect! The correct answer is Central Processing Unit.)

# Question 2
answer = input(What does RAM stand for )
if answer.lower() == random access memory
    print(Correct!)
    score += 1
else
    print(Incorrect! The correct answer is Random Access Memory.)

# Question 3
answer = input(What does ROM stand for )
if answer.lower() == read only memory
    print(Correct!)
    score += 1
else
    print(Incorrect! The correct answer is Read Only Memory.)

# Final score display
print(You got  + str(score) +  questions correct!)
print(You got  + str((score  3)  100) + % correct!)
