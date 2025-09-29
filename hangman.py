import random
from hanagman_words import word_list
print('''
       _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/
      ''')


hangman=[ """ 
____
|/   |
|   
|    
|    
|    
|
|_____
""",
"""
 ____
|/   |
|   (_)
|    
|    
|    
|
|_____
""",
"""
 ____
|/   |
|   (_)
|    |
|    |    
|    
|
|_____
""",
"""
 ____
|/   |
|   (_)
|   \|
|    |
|    
|
|_____
""",
"""
 ____
|/   |
|   (_)
|   \|/
|    |
|    
|
|_____
""",
"""
 ____
|/   |
|   (_)
|   \|/
|    |
|   / 
|
|_____
""",
"""
 ____
|/   |
|   (_)
|   \|/
|    |
|   / \
|
|_____
"""]

choosen_word=random.choice(word_list).lower()

placeholder=""
for char in choosen_word:
    placeholder+="_"
print(f"Guess a letter{placeholder}")

correct_list=[]
game_over=False
lives=6
wrong=0
while not game_over:
    guess=input("Guess a letter: ").lower()
    display=""
    if guess not in choosen_word:
        lives-=1
        wrong+=1
        print(hangman[wrong])
    if lives ==0:
        print("Game over")
        print("You lost!")
        break
    for letter in choosen_word:
        if guess==letter:
            display += guess
            correct_list.append(guess)
        elif letter in correct_list:
            display += letter
        else:
            display +="_"
            

    print(display)
    print(f"***********{lives}/6*********************")

    if "_" not in display :
        game_over=True
        print("you win!")
