name = ''
while not name: # Instead of not name != ''
    print('Enter your name:')
    name = input()
print('How many guests will you have?')
numOfGuests = int(input())
if numOfGuests: # Instead of numOfGuests != 0
    print('Be sure to have enough room for all your guests.')