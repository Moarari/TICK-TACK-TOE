import os
def clear():
    os.system("cls")
clear()
ciselka=['1','2','3','4','5','6','7','8','9'] 
p1=True
s1=' '
s2=' '
g1=' '
g2=' '
g3=' '
g4=' '
g5=' '
g6=' '
g7=' '
g8=' '
g9=' '
print('Welcome to TICK TACK TOE:!')
print('')
def XorO():
    global s1, s2
    print('Choose between X or O')
    vstup = input()
    if vstup == 'X':
        s1='X'
        s2='O'
    elif vstup == 'O':
        s1='O'
        s2='X'
    else:
        XorO()
XorO()
print(f'Player {s1} starts:')
def ask1():
    global s1,s2, g1,g2,g3,g4,g5,g6,g7,g8,g9,p1
    p1=False
    print(f'Choose number where you want to place your {s1}')
    vstup=input()
    if vstup == '1':
        if g1 == ' ':
            g1 = s1
            if g1 == s1 and g2 == s1 and g3 == s1 or g4 == s1 and g5 == s1 and g6 == s1 or g7 == s1 and g8 == s1 and g9 == s1 or g7 == s1 and g4 == s1 and g1 == s1 or g8 == s1 and g5 == s1 and g2 == s1 or g9 == s1 and g6 == s1 and g3 == s1 or g1 == s1 and g5 == s1 and g9 == s1 or g3 == s1 and g5 == s1 and g7 == s1:
                clear()
                print(f'Player {s1} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask1()
    elif vstup == '2':
        if g2 == ' ':
            g2 = s1
            if g1 == s1 and g2 == s1 and g3 == s1 or g4 == s1 and g5 == s1 and g6 == s1 or g7 == s1 and g8 == s1 and g9 == s1 or g7 == s1 and g4 == s1 and g1 == s1 or g8 == s1 and g5 == s1 and g2 == s1 or g9 == s1 and g6 == s1 and g3 == s1 or g1 == s1 and g5 == s1 and g9 == s1 or g3 == s1 and g5 == s1 and g7 == s1:
                print(f'Player {s1} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask1()
    elif vstup == '3':
        if g3 == ' ':
            g3 = s1
            if g1 == s1 and g2 == s1 and g3 == s1 or g4 == s1 and g5 == s1 and g6 == s1 or g7 == s1 and g8 == s1 and g9 == s1 or g7 == s1 and g4 == s1 and g1 == s1 or g8 == s1 and g5 == s1 and g2 == s1 or g9 == s1 and g6 == s1 and g3 == s1 or g1 == s1 and g5 == s1 and g9 == s1 or g3 == s1 and g5 == s1 and g7 == s1:
                clear()
                print(f'Player {s1} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
    elif vstup == '4':
        if g4 == ' ':
            g4 = s1
            if g1 == s1 and g2 == s1 and g3 == s1 or g4 == s1 and g5 == s1 and g6 == s1 or g7 == s1 and g8 == s1 and g9 == s1 or g7 == s1 and g4 == s1 and g1 == s1 or g8 == s1 and g5 == s1 and g2 == s1 or g9 == s1 and g6 == s1 and g3 == s1 or g1 == s1 and g5 == s1 and g9 == s1 or g3 == s1 and g5 == s1 and g7 == s1:
                print(f'Player {s1} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask1()
    elif vstup == '5':
        if g5 == ' ':
            g5 = s1
            if g1 == s1 and g2 == s1 and g3 == s1 or g4 == s1 and g5 == s1 and g6 == s1 or g7 == s1 and g8 == s1 and g9 == s1 or g7 == s1 and g4 == s1 and g1 == s1 or g8 == s1 and g5 == s1 and g2 == s1 or g9 == s1 and g6 == s1 and g3 == s1 or g1 == s1 and g5 == s1 and g9 == s1 or g3 == s1 and g5 == s1 and g7 == s1:
                clear()
                print(f'Player {s1} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask1() 
    elif vstup == '6':
        if g6 == ' ':
            g6 = s1
            if g1 == s1 and g2 == s1 and g3 == s1 or g4 == s1 and g5 == s1 and g6 == s1 or g7 == s1 and g8 == s1 and g9 == s1 or g7 == s1 and g4 == s1 and g1 == s1 or g8 == s1 and g5 == s1 and g2 == s1 or g9 == s1 and g6 == s1 and g3 == s1 or g1 == s1 and g5 == s1 and g9 == s1 or g3 == s1 and g5 == s1 and g7 == s1:
                clear()
                print(f'Player {s1} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask1()
    elif vstup == '7':
        if g7 == ' ':
            g7 = s1
            if g1 == s1 and g2 == s1 and g3 == s1 or g4 == s1 and g5 == s1 and g6 == s1 or g7 == s1 and g8 == s1 and g9 == s1 or g7 == s1 and g4 == s1 and g1 == s1 or g8 == s1 and g5 == s1 and g2 == s1 or g9 == s1 and g6 == s1 and g3 == s1 or g1 == s1 and g5 == s1 and g9 == s1 or g3 == s1 and g5 == s1 and g7 == s1:
                clear()
                print(f'Player {s1} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask1()
    elif vstup == '8':
        if g8 == ' ':
            g8 = s1
            if g1 == s1 and g2 == s1 and g3 == s1 or g4 == s1 and g5 == s1 and g6 == s1 or g7 == s1 and g8 == s1 and g9 == s1 or g7 == s1 and g4 == s1 and g1 == s1 or g8 == s1 and g5 == s1 and g2 == s1 or g9 == s1 and g6 == s1 and g3 == s1 or g1 == s1 and g5 == s1 and g9 == s1 or g3 == s1 and g5 == s1 and g7 == s1:
                clear()
                print(f'Player {s1} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask1()
    elif vstup == '9':
        if g9 == ' ':
            g9 = s1
            if g1 == s1 and g2 == s1 and g3 == s1 or g4 == s1 and g5 == s1 and g6 == s1 or g7 == s1 and g8 == s1 and g9 == s1 or g7 == s1 and g4 == s1 and g1 == s1 or g8 == s1 and g5 == s1 and g2 == s1 or g9 == s1 and g6 == s1 and g3 == s1 or g1 == s1 and g5 == s1 and g9 == s1 or g3 == s1 and g5 == s1 and g7 == s1:
                clear()
                print(f'Player {s1} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()

            else:    
                game1()
        ask1()
    else:           
        ask1()    
def ask2():
    global s1,s2, g1,g2,g3,g4,g5,g6,g7,g8,g9,p1
    p1=True
    print(f'Choose number where you want to place your {s2}')
    vstup=input()
    if vstup == '1':
        if g1 == ' ':
            g1 = s2
            if g1 == s2 and g2 == s2 and g3 == s2 or g4 == s2 and g5 == s2 and g6 == s2 or g7 == s2 and g8 == s2 and g9 == s2 or g7 == s2 and g4 == s2 and g1 == s2 or g8 == s2 and g5 == s2 and g2 == s2 or g9 == s2 and g6 == s2 and g3 == s2 or g1 == s2 and g5 == s2 and g9 == s2 or g3 == s2 and g5 == s2 and g7 == s2:
                clear()
                print(f'Player {s2} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask2()
    elif vstup == '2':
        if g2 == ' ':
            g2 = s2
            if g1 == s2 and g2 == s2 and g3 == s2 or g4 == s2 and g5 == s2 and g6 == s2 or g7 == s2 and g8 == s2 and g9 == s2 or g7 == s2 and g4 == s2 and g1 == s2 or g8 == s2 and g5 == s2 and g2 == s2 or g9 == s2 and g6 == s2 and g3 == s2 or g1 == s2 and g5 == s2 and g9 == s2 or g3 == s2 and g5 == s2 and g7 == s2:
                clear()
                print(f'Player {s2} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask2()
    elif vstup == '3':
        if g3 == ' ':
            g3 = s2
            if g1 == s2 and g2 == s2 and g3 == s2 or g4 == s2 and g5 == s2 and g6 == s2 or g7 == s2 and g8 == s2 and g9 == s2 or g7 == s2 and g4 == s2 and g1 == s2 or g8 == s2 and g5 == s2 and g2 == s2 or g9 == s2 and g6 == s2 and g3 == s2 or g1 == s2 and g5 == s2 and g9 == s2 or g3 == s2 and g5 == s2 and g7 == s2:
                clear()
                print(f'Player {s2} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask2()
    elif vstup == '4':
        if g4 == ' ':
            g4 = s2
            if g1 == s2 and g2 == s2 and g3 == s2 or g4 == s2 and g5 == s2 and g6 == s2 or g7 == s2 and g8 == s2 and g9 == s2 or g7 == s2 and g4 == s2 and g1 == s2 or g8 == s2 and g5 == s2 and g2 == s2 or g9 == s2 and g6 == s2 and g3 == s2 or g1 == s2 and g5 == s2 and g9 == s2 or g3 == s2 and g5 == s2 and g7 == s2:
                clear()
                print(f'Player {s2} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask2()
    elif vstup == '5':
        if g5 == ' ':
            g5 = s2
            if g1 == s2 and g2 == s2 and g3 == s2 or g4 == s2 and g5 == s2 and g6 == s2 or g7 == s2 and g8 == s2 and g9 == s2 or g7 == s2 and g4 == s2 and g1 == s2 or g8 == s2 and g5 == s2 and g2 == s2 or g9 == s2 and g6 == s2 and g3 == s2 or g1 == s2 and g5 == s2 and g9 == s2 or g3 == s2 and g5 == s2 and g7 == s2:
                clear()
                print(f'Player {s2} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask2() 
    elif vstup == '6':
        if g6 == ' ':
            g6 = s2
            if g1 == s2 and g2 == s2 and g3 == s2 or g4 == s2 and g5 == s2 and g6 == s2 or g7 == s2 and g8 == s2 and g9 == s2 or g7 == s2 and g4 == s2 and g1 == s2 or g8 == s2 and g5 == s2 and g2 == s2 or g9 == s2 and g6 == s2 and g3 == s2 or g1 == s2 and g5 == s2 and g9 == s2 or g3 == s2 and g5 == s2 and g7 == s2:
                clear()
                print(f'Player {s2} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask2()
    elif vstup == '7':
        if g7 == ' ':
            g7 = s2
            if g1 == s2 and g2 == s2 and g3 == s2 or g4 == s2 and g5 == s2 and g6 == s2 or g7 == s2 and g8 == s2 and g9 == s2 or g7 == s2 and g4 == s2 and g1 == s2 or g8 == s2 and g5 == s2 and g2 == s2 or g9 == s2 and g6 == s2 and g3 == s2 or g1 == s2 and g5 == s2 and g9 == s2 or g3 == s2 and g5 == s2 and g7 == s2:
                clear()
                print(f'Player {s2} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask2()
    elif vstup == '8':
        if g8 == ' ':
            g8 = s2
            if g1 == s2 and g2 == s2 and g3 == s2 or g4 == s2 and g5 == s2 and g6 == s2 or g7 == s2 and g8 == s2 and g9 == s2 or g7 == s2 and g4 == s2 and g1 == s2 or g8 == s2 and g5 == s2 and g2 == s2 or g9 == s2 and g6 == s2 and g3 == s2 or g1 == s2 and g5 == s2 and g9 == s2 or g3 == s2 and g5 == s2 and g7 == s2:
                clear()
                print(f'Player {s2} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()
            else:    
                game1()
        ask2()
    elif vstup == '9':
        if g9 == ' ':
            g9 = s2
            if g1 == s2 and g2 == s2 and g3 == s2 or g4 == s2 and g5 == s2 and g6 == s2 or g7 == s2 and g8 == s2 and g9 == s2 or g7 == s2 and g4 == s2 and g1 == s2 or g8 == s2 and g5 == s2 and g2 == s2 or g9 == s2 and g6 == s2 and g3 == s2 or g1 == s2 and g5 == s2 and g9 == s2 or g3 == s2 and g5 == s2 and g7 == s2:
                clear()
                print(f'Player {s2} WINS')
                print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
                quit()

            else:    
                game1()
        ask2()
    else:           
        ask2()
def game1():
    global s1,s2,g1,g2,g3,g4,g5,g6,g7,g8,g9,p1
    clear()
    if g1!=' ' and g2!=' ' and g3!=' ' and g4!=' ' and g5!=' ' and g6!=' ' and g7!=' ' and g8!=' ' and g9 !=' ':
        print('StaleMate no one wins.')
        print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
        quit()
        

    print(f'''
    +---+---+---+     +---+---+---+  
    | {g7} | {g8} | {g9} |     | 7 | 8 | 9 |
    +---+---+---+     +---+---+---+
    | {g4} | {g5} | {g6} |     | 4 | 5 | 6 |
    +---+---+---+     +---+---+---+
    | {g1} | {g2} | {g3} |     | 1 | 2 | 3 |
    +---+---+---+     +---+---+---+
    
    ''')
    if p1 == True:  
        ask1()
    else:
        ask2()
game1()