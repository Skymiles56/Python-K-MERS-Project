def find_min(change_value, data_set): 
    rows = [float ('inf')] * (change_value + 1)  
    rows[0] = 0 
    coins_used = [0] * (change_value + 1)
    for num in range(change_value + 1): 
        for coin in data_set: 
          if coin <= num: 
           if rows[num- coin] + 1 < rows[num]:
            rows[num] = min(rows[num], rows[num- coin]+1) 
            coins_used[num] = coin


    coins_list = []
    current_amount = change_value
    while current_amount > 0:
            coin = coins_used[current_amount]
            if coin == 0:
               break
            coins_list.append(coin)
            current_amount -= coin
    return rows[change_value], coins_list, 

coin_names = {1: 'penny', 5: 'nickle', 10: 'dime', 20: 'twenty_cent', 25: 'quarter_dollar', 50: 'half_dollar'}
try:
    coin_names_list = []
    values = float(input("Please enter a number: ")) 

    change_value = int(values * 100)  
    if change_value <= 0:
       print("Please enter a number above 0")
   
    else:  
        data_set = [1,5,10,20,25,50]    
        min_coins, coin_list = find_min(change_value, data_set)
        for a in coin_list:
           coin_value = coin_names.get(a)
           if coin_value is not None:
            coin_names_list.append(coin_value)

              
        print(f"the minimum change for ${values:.2f}: {min_coins} coin(s)  {coin_list} this took: {coin_names_list}")
except ValueError:
   print("Please only enter a number")  
   print()
     
