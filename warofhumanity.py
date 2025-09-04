import pygame,pyautogui,random
#pygame.init()
pygame.font.init()
pygame.mixer.init()
WIDTH,HEIGHT=pyautogui.size()

warzone=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("war of humanity")
gamestate="start"

#ship dimensions
sw,sh=WIDTH/16,HEIGHT/9

#images
bg=pygame.transform.scale(pygame.image.load("spacebg.jpg"),(WIDTH,HEIGHT))
sp1=pygame.transform.scale(pygame.image.load("protector.png"),(sw,sh))
sp1=pygame.transform.rotate(sp1,90)
sp2=pygame.transform.rotate(pygame.transform.scale(pygame.image.load("invader.png"),(sw,sh)),-90)

YELLOW_HIT=pygame.USEREVENT+1
RED_HIT=pygame.USEREVENT+2
font=pygame.font.SysFont("comicsense",30)
gameoverfont=pygame.font.SysFont("comicsense",70)
BORDER=pygame.Rect(WIDTH/2-10,0,20,HEIGHT)
def red_movement(key_pressed,red):
    if key_pressed[pygame.K_a] and red.x>0:
        red.x-=5
    if key_pressed[pygame.K_d] and red.x+red.width<BORDER.x:
        red.x+=5
    if key_pressed[pygame.K_w] and red.y>0:
        red.y-=5
    if key_pressed[pygame.K_s] and red.y+red.height<HEIGHT:
        red.y+=5
    

def yellow_movement(key_pressed,yellow):
    if key_pressed[pygame.K_j] and yellow.x>BORDER.x+BORDER.width:
        yellow.x-=5
    if key_pressed[pygame.K_l] and yellow.x<WIDTH-yellow.width:
        yellow.x+=5
    if key_pressed[pygame.K_i] and yellow.y>0:
        yellow.y-=5
    if key_pressed[pygame.K_k] and yellow.y+yellow.height<HEIGHT:
        yellow.y+=5

def handy_bullets(red,yellow,red_bullets,yellow_bullets):
    for i in red_bullets:
        i.x+=10
        if i.colliderect(yellow):
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            red_bullets.remove(i)
        if i.x>WIDTH:
            red_bullets.remove(i)


    for i in yellow_bullets:
        i.x-=10
        if i.colliderect(red):
            pygame.event.post(pygame.event.Event(RED_HIT))
            yellow_bullets.remove(i)
        if i.x<0:
            yellow_bullets.remove(i)
#display
def display_window(red,yellow,red_bullets,yellow_bullets,red_health,yellow_health,winner):
    if gamestate=="start":
        text1=gameoverfont.render("Controls-wasd for red and ijkl for yellow", True,"white")
        text2=gameoverfont.render("shoot with e for red and u for yellow", True,"white")
        text3=gameoverfont.render("press space to start", True,"white")
        text4=gameoverfont.render("whose ever health becomes zero looses", True,"white")
        warzone.blit(text1,(WIDTH/4,HEIGHT/4))
        warzone.blit(text2,(WIDTH/4,HEIGHT/3))
        warzone.blit(text3,(WIDTH/4,HEIGHT/2.5))
        warzone.blit(text4,(WIDTH/4,HEIGHT/2))

    if gamestate=="play":     
        warzone.blit(bg,(0,0))
        warzone.blit(sp1,(red.x,red.y))
        warzone.blit(sp2,(yellow.x,yellow.y))
        pygame.draw.rect(warzone,"red",BORDER)
        #pygame.draw.rect(warzone,"blue",red)
        #pygame.draw.rect(warzone,"yellow",yellow)
        for i in red_bullets:
            pygame.draw.rect(warzone,"red",i)
        for i in yellow_bullets:
            pygame.draw.rect(warzone,"yellow",i)
        red_text=font.render("red_health="+str(red_health),True,"green")
        yellow_text=font.render("yellow_health="+str(yellow_health),True,"green")
        warzone.blit(red_text,(20,20))
        warzone.blit(yellow_text,(WIDTH-250,20))
    if gamestate=="win":
        warzone.fill("black")
        winner_text=gameoverfont.render(winner,True,"white")
        warzone.blit(winner_text,( WIDTH/2.5,HEIGHT/2))
    pygame.display.update()
    #print(sp1)


#main execution
def main():
    global gamestate
    red=pygame.Rect(100,HEIGHT/2,sw,sh)
    yellow=pygame.Rect(WIDTH-140,HEIGHT/2,sw,sh)
    red_bullets=[]
    yellow_bullets=[]
    red_health=10
    yellow_health=10
    gameover=False
    while not gameover:
        for e in pygame.event.get():
            print(e)
            if e.type==pygame.QUIT:
                pygame.quit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_e:
                    bullet=pygame.Rect(red.x+red.width,red.y+red.height/2,20,5)
                    red_bullets.append(bullet)
                if e.key==pygame.K_u:
                    bullet=pygame.Rect(yellow.x,yellow.y+yellow.height/2,20,5)
                    yellow_bullets.append(bullet)
                if e.key==pygame.K_SPACE and gamestate=="start":
                    gamestate="play"

            if e.type==RED_HIT:
                red_health-=1
            if e.type==YELLOW_HIT: 
                yellow_health-=1
        winner=""
        if red_health<1:
            winner="yellow wins"
        if yellow_health<1:
            winner="red wins"
        if winner!="":
            gamestate="win"
    

        key_pressed=pygame.key.get_pressed()
        
        red_movement(key_pressed,red)
        yellow_movement(key_pressed,yellow)
        handy_bullets(red,yellow,red_bullets,yellow_bullets)
        display_window(red,yellow,red_bullets,yellow_bullets,red_health,yellow_health,winner)
main()

