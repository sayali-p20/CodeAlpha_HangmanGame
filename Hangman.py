import random

print("welcome to hangman game..")

words=['apple','banana','python','india','house']

selected_word=random.choice(words)
Attempt=6
empty_list=[]

while Attempt > 0:
    letter=input("enter letter:").lower()
    if letter in selected_word:
        if letter not in empty_list:
            empty_list.append(letter)
            print("Valid Letter..")
            print("now you have guess this correct letters..",empty_list)
       
    else:
        Attempt=Attempt-1
        print("invalid letter..Now you have only",Attempt,"attempts left..")
        
    display_word=''
    
    for i in selected_word:
        if i in empty_list:
            display_word += i + " " 
        else:
            display_word += "_"
    print("word:",display_word)  
    win=True
    
    for i in selected_word:
        if i not in empty_list:
            win= False
            break
     
    if win:
        print("congratulations! You Won")
        print("The word Was",selected_word)
if Attempt ==0:    
        print("Game Over..")
        print("correct word was..",selected_word)
                
         
                         
        
    