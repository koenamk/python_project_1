## A basic geography game that asks questions, keeps score, and presents the score
## at the end of the game.

print("Welcome to Capitals Guessr, where you can check how well you know the world in 3 questions")

willing = input("Do you want to play this game? (Type Y or N): ")

acc = 0

loq = ['Capital of Denmark', 'Capital of Mongolia', 'Capital of Morocco']
loa = ['Copenhagen', 'Ulan Bator', 'Rabat']

def capitals_guessr(loq, loa, acc):
    if not loq:  # Check if the list is empty
        print('Thanks for playing! Your score was ' + str(acc))
        return
    
    print(loq[0])
    ans = input(' ')
    
    if loa[0] == ans:
        return capitals_guessr(loq[1:], loa[1:], acc+1)
    else:
        return capitals_guessr(loq[1:], loa[1:], acc)

if willing == 'Y':
  print("Cool! A rule: please follow English capitalization rules. Let's get started!")
  capitals_guessr(loq, loa, 0)
else:
  print("Thanks for checking this out!")