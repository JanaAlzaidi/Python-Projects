import random
user=input("Do you want to play <Gussing Numbers> with me?")
text=['yes','Yes','YES']
rand_num= random.randint(1,100)
#print(rand_num)
if user.lower() == 'yes':
    print("Ok.Let's start :)")
    user_num = int(input("Enter your gussing number:"))
    while user_num!=rand_num:
        if user_num> rand_num:
            user_num = int(input("Guess Smaller:"))
        elif user_num < rand_num:
            user_num = int(input("Guess Bigger:"))
    print("You Did It. Bravo")

else:
        print("See you soon!")

