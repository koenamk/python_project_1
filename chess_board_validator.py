## isValidChessBoard() takes a chess board and its pieces and returns a Boolean value
## depending on the validity of the chess board.

## isValidChessBoard: Dict -> Bool

## valid_spaces 1a to 8h

chessPlaces = ['1a', '1b', '1c', '1d', '1e', '1f', '1g', '1h',
               '2a', '2b', '2c', '2d', '2e', '2f', '2g', '2h',
               '3a', '3b', '3c', '3d', '3e', '3f', '3g', '3h'
               '4a', '4b', '4c', '4d', '4e', '4f', '4g', '4h',
               '5a', '5b', '5c', '5d', '5e', '5f', '5g', '5h',
               '6a', '6b', '6c', '6d', '6e', '6f', '6g', '6h',
               '7a', '7b', '7c', '7d', '7e', '7f', '7g', '7h',
               '8a', '8b', '8c', '8d', '8e', '8f', '8g', '8h',]

chessBoardPieces = ['pawn', 'knight', 'bishop', 'rook', 'queen', 'king']

trial = {'bpawn': 0, 'bknight': 0, 'bbishop': 0, 'brook': 0, 'bqueen': 0, 'bking': 0,
         'wpawn': 0, 'wknight': 0, 'wbishop': 0, 'wrook': 0, 'wqueen': 0, 'wking': 0}

def isValidChessBoard(dict):
  tag1 = False
  for k in dict: ## checks if the position is valid
    if k in chessPlaces:
      continue
    else:
      return tag1
    
  for v in dict.values(): ## checks if the pieces are valid
    if v[1:] not in chessBoardPieces:
      return tag1
    else:
      continue

  for piece in dict.values(): ## checks if the number of pieces is valid
    if piece in trial:
      trial[piece] += 1
  
  if any(piece[key] > 8 for key in ('bpawn', 'wpawn')): 
    return tag1
  elif any(piece[key] > 2 for key in ('bknight' or 'wknight' or 'bbishop' or 'wbishop' or 'brook' or 'wrook')):
    return tag1
  elif any(piece[key] > 1 for key in ('bqueen' or 'wqueen' or 'bking' or 'wking')):
    return tag1
  else:
    tag1 = True
    return tag1