import random
#some functions for random library
#random.randomint(1,100) => pick a random integer between 1 and 99
#random.random(1.0,100.0) => pick a random float number between 1 and 99
#random.uniform(a, b) -> pic 7.89762
# random.choice(liste || tuple) => pick one elmnt from list or tuple
#print(random.choices(list, k=n)) => pick n random elmnts
#random.shuffle(liste) => changes it orders
#random.seed(10)
random.seed(10)

x = int(input("Enter a lower number : "))
w = int(input("Enter a upper number : "))

number = random.randint(x,w)
cmp = 0
print("You have to guess a number between 1 and 100 : ")
while True:
    cmp = cmp+1
    guess = int(input("Hmm  guess a number : "))
    if guess<number:
        print("Too low ! Try again.")
    elif guess>number:
        print("Too high ! Try again cookie.")
    else: 
        print("Correct ! U get the number")
        break
    

print("Total guess : ",cmp)