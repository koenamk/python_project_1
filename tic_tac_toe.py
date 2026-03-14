## A tic-tac-toe game. 

the_board = {'1' : ' ', '2' : ' ', '3' : ' ',
             '4' : ' ', '5' : ' ', '6' : ' ',
             '7' : ' ', '8' : ' ', '9' : ' '}

def print_board(board):
  print(board['1'] + '|' + board['2'] + '|' + board['3'])
  print('-+-+-')
  print(board['4'] + '|' + board['5'] + '|' + board['6'])
  print('-+-+-')
  print(board['7'] + '|' + board['8'] + '|' + board['9'])

def game():
  turn = 'X'
  count = 0
  for i in range(10):

    print_board(the_board)
    print('Turn ' + turn + '. Which space?')

    space = input()

    if the_board[space] == ' ':
      the_board[space] = turn
      count += 1
    else:
      print('That place is already filled.\nWhich place?')
      continue

    if count >= 5:
      if the_board['1'] == the_board['2'] == the_board['3'] != ' ': #top row
        print_board(the_board)
        print('Game over. ' + turn + ' won.')
        break
      elif the_board['4'] == the_board['5'] == the_board['6'] != ' ': #mid row
        print_board(the_board)
        print('Game over. ' + turn + ' won.')
        break
      elif the_board['7'] == the_board['8'] == the_board['9'] != ' ': #bottom row
        print_board(the_board)
        print('Game over. ' + turn + ' won.')
        break
      elif the_board['1'] == the_board['5'] == the_board['9'] != ' ': #left diagonal
        print_board(the_board)
        print('Game over. ' + turn + ' won.')
        break
      elif the_board['3'] == the_board['5'] == the_board['7'] != ' ': #right diagonal
        print_board(the_board)
        print('Game over. ' + turn + ' won.')
        break
      elif the_board['1'] == the_board['4'] == the_board['7'] != ' ': #first column
        print_board(the_board)
        print('Game over. ' + turn + ' won.')
        break
      elif the_board['2'] == the_board['5'] == the_board['8'] != ' ': #mid column
        print_board(the_board)
        print('Game over. ' + turn + ' won.')
        break
      elif the_board['3'] == the_board['6'] == the_board['9'] != ' ': #last column
        print_board(the_board)
        print('Game over. ' + turn + ' won.')
        break

    if count == 9:
      print("Game over. It's a tie!")

    if turn == 'X':
      turn = '0'
      count += 1
    else:
      turn = 'X'
      count += 1

  restart = input('Do you want to play again?(Y/N)')
  if restart == 'Y':
    for key in the_board.keys():
      key = ' '
      game()

game()