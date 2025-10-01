
correctNumber=42 
number=int(input("Guess the secret number "))
while number!=correctNumber:
    if number<correctNumber: 
        print ("too low! Try again .") 
        number=int(input ("Guess the secret number ") )    
    elif number >correctNumber: 
        print("too high! Try again . ") 
        number=int(input ("Guess the secret number ") )     
        
    else  :
      break  
    print ("congratulations !You've guessed it.")