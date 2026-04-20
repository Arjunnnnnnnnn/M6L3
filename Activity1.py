import pygame
import random

pygame.init()

a=pygame.display.set_mode((600,500))
#bg color
blue=pygame.Color('blue')
lightblue=pygame.Color('light blue')
yellow=pygame.Color('yellow')
purple=pygame.Color('purple')
#sprite color
magenta=pygame.Color('magenta')
green=pygame.Color('green')
pink=pygame.Color('pink')
white=pygame.Color('white')

bg_clr=[blue,lightblue,yellow,purple]
s_clr=[magenta,green,pink,white]

s_change=random.choice(s_clr)
bg_change=random.choice(bg_clr)

x=255
y=235
clr=(255,255,255)
true=True
while true:
    a.fill(bg_change)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            true=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP:
                y-=100
            if event.key==pygame.K_DOWN:
                y+=100
            if event.key==pygame.K_LEFT:
                x-=100
            if event.key==pygame.K_RIGHT:
                x+=100  


    bounce=False
    if x<0:
        x=0
        bounce=True
    if x>525:
        x=525
        bounce=True
    if y<0:
        y=0
        bounce=True
    if y>425:
        y=425
        bounce=True
    
    
    
    if bounce:
        s_change=random.choice(s_clr)
        bg_change=random.choice(bg_clr)

        

    pygame.draw.rect(a,s_change,pygame.Rect(x,y,75,75))
    pygame.display.flip()