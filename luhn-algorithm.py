## Luhn Algorithm to verify card number
def is_card_number(card_number):
  trans1 = str.maketrans({'-':'', ' ':''})
  card = card_number.translate(trans1)

def verify_luhn():
  reverse_card = card[::-1]
  even_sequence = reverse_card[::1]
  odd_sequence = reverse_card[::2]

  acc_e = 0
  for e in even_sequence:
    if (e*2)>10:
      acc_e += ((e*2)//10) + ((e*2)%10)
    else:
      acc_e += e*2
  
  for o in odd_sequence: