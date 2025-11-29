
balance = 3000

def buy_things(item, price):
    
    # drem_phone = 'xphone'
    balance = balance-price
    # global balance 
    print(f'previous blace value ', balance)
    # balance= balance-price
    print(f'balance after buying {item}', balance)


buy_things('sunglass', 1000)
print('global balance after buy', balance)
