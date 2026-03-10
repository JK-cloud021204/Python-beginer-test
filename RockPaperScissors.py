import random
user_action = input('Enter a choice of rock, paper, or scissor: ')
possible_action = ['rock', 'paper', 'scissor']
computer_action = random.choice(possible_action)
print('you chose ' + user_action + '. computer chose '+ computer_action)

if user_action == computer_action:
    print('Both players selected ' + user_action + '. It is a tie')

elif user_action == 'rock':
    if computer_action == 'scissor':
        print('Rock smashes scissors. You win!')
    else:
        print('Paper covers rock. You lose!')


elif user_action == 'scissor':
    if computer_action == 'paper':
        print('Scissors cuts the paper. You win!')
    else:
        print('Rock smashes scissors. You lose!')

elif user_action == 'paper':
    if computer_action == 'rock':
        print('Paper covers the rock. You win!')
    else:
        print('Scissors cuts paper. You lose!')