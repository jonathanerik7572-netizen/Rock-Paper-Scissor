#program to play the game of rock paper scissor with a computer

import random

def rand(g,m,c):
    for i in range(r):
        ch=random.choice(g)
        print("computer choice is ",ch)
        p=me()
        print("your output is",p)
        m,c=check(p,ch,m,c) 
    return(m,c)
        
def me():
    u=input("enter (rock,paper or scissors: )")
    u=u.strip().lower()
    return u

def check(ans,com,m,c):
    if ans==com:
        print("same items")
        m=m
        c=c

    elif ans=="rock" and com=="paper":
        print("computer gets 1 point")
        m=m
        c=c+1
    elif ans=="rock" and com=="scissor":
        print("man gets 1 point")
        m=m+1
        c=c
    elif ans=="paper" and com=="rock":
        print("man gets 1 point")
        m=m+1
        c=c
    elif ans=="paper" and com=="scissor":
        print("computer get 1 point")
        m=m
        c=c+1
    elif ans=="scissor" and com=="rock":
        print("computer get 1 point")
        m=m
        c=c+1
    elif ans=="scissor" and com=="paper":
        print("man get 1 point")
        m=m+1
        c=c
    else: 
        print("invalid")

    return(m,c)

g=["rock","paper","scissor"]
m=0
c=0
r=int(input("enter number of rounds"))

m,c=rand(g,m,c)
print('\n')
print("score of computer is",c)
print("score of man is",m)
if m>c:
    print("man won the game")
elif c>m:
    print("computer won the game")
else:
    print("tie")
    r = 1
    m, c = rand(g, m, c)

    if m > c:
        print("man won the game")
    elif c > m:
        print("computer won the game")
    else:
        print("still a tie")
    
    
