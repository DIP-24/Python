import random

print("\n\nWELCOME TO THIS GAME OF ROCK-PAPER-SCISSOR !!!")
print("select your option:-\n")

while True:

    #Display
    print("0 for ROCK")
    print("1 for PAPER")
    print("2 for SCISSOR")
    print("3 to EXIT")
    u_ch=int(input("choose your move: "))
    
    #Other inputs
    if(u_ch>=3):
        if(u_ch==3):
            break
        else:
            print("Wrong Selection")

    display=["rock","paper","scissor"]
    c_ch=random.randint(0,2)
    
    if(u_ch==0):        #ROCK

        if(c_ch==1):        #PAPER
            print('''
    _______                      _______
---'    ___)__            ______(___    '---
       (______)          (_________
       (_______)        (__________
       (_____)           (__________
---.___(____)              (___________.---
''')
            print()
            print(display[c_ch],"won")  #PAPER WON

        elif(c_ch==2):      #SCISSOR
            print('''
    _______                      ______
---'    ___)__            ______(___   '---
       (______)          (_________
       (_______)        (__________
       (_____)               (____)
---.___(____)                 (___)____.---
''')
            print()
            print(display[u_ch],"won")  #ROCK WON

        else:
            print('''
    _______                        _______
---'    ___)__                  __(___    '---
       (______)                (______)
       (_______)              (_______)
       (_____)                  (_____)
---.___(____)                    (____)___.---
''')
            print()
            print("DRAW !!! Try Again !!!")

    if(u_ch==1):        #PAPER

        if(c_ch==2):        #SCISSOR
            print('''
    _______                              _______
---'   ____)______                ______(___    '---
        __________)              (_________
        ___________)            (__________
       __________)                   (_____)
---.___________)                      (____)____.---             
''')
            print()
            print(display[c_ch],"won")  #SCISSOR WON

        elif(c_ch==0):      #ROCK
            print('''
    _______                             _______
---'   ____)______                   __(___    '---
        __________)                 (_____)
        ___________)               (______)
       __________)                  (_____)
---.___________)                     (____)____.---             
''')
            print()
            print(display[u_ch],"won")  #PAPER WON

        else:
            print('''
    _______                             _______
---'   ____)______              _______(___    '---
        __________)            (__________
        ___________)          (___________
       __________)              (__________
---.___________)                  (____________.---             
''')
            print()
            print("DRAW !!! Try Again !!!")
    
    if(u_ch==2):        #SCISSOR

        if(c_ch==0):        #ROCK
            print('''
    _______                             _______
---'   ____)______                   __(____   '---
        __________)                 (______)
        ___________)               (_______)
       (_____)                      (______)
---.___(____)                        (_____)___.---                
''')
            print()
            print(display[c_ch],"won")  #ROCK WON

        elif(c_ch==1):      #PAPER
            print('''
    _______                             _______
---'   ____)______                   __(____   '---
        __________)                 (______)
        ___________)               (_______)
       (_____)                      (______)
---.___(____)                        (_____)___.---                
''')
            print()
            print(display[u_ch],"won")  #SCISSOR 
            
        else:
            print('''
    _______                             _______
---'   ____)______              _______(____   '---
        __________)            (___________
        ___________)          (____________
       (_____)                      (______)
---.___(____)                        (_____)___.---                
''')
            print()
            print("DRAW !!! Try Again !!!")

    print("\n\n###--------------------------------###\n\n")
