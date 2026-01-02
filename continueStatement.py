while True:
    print('Who are you?')
    name = input()
    if name != 'Joe':
        continue # Jump back to the start of the loop
    print('Hello, Joe. What is the password? (It is a fish.)')
    password = input()
    if password == 'swordfish':
        break
