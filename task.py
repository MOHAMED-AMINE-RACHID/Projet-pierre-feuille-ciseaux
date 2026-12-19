import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

choix = input("For rock : R\nFor Paper : P\nFor scissors : S\n")


les_3_choix = [rock, paper, scissors]
un_choix_aleatoire = random.choice(les_3_choix)
print(f"this is computer choice\n{un_choix_aleatoire}")

if un_choix_aleatoire == rock and choix == "P":
    print(paper)
    print("Congrats! You won!")

elif un_choix_aleatoire == paper and choix == "S":
    print(scissors)
    print("Congrats! You won!")

elif un_choix_aleatoire == scissors and choix == "R":
    print(rock)
    print("Congrats! You won!")

elif un_choix_aleatoire == choix :
    print(f"this is ur choice\n{un_choix}")
    print("draw")

else :
    if choix == "P":
        print(f"this is ur choice\n{paper}")
        print("You lose!")
    elif choix == "S":
        print(f"this is ur choice\n{scissors}")
        print("You lose!")
    elif choix == "R":
        print(f"this is ur choice\n{rock}")
        print("You lose")
    else :
        print("invalid prompt")