import pygame
import math
import queue
import time
import json

WIDTH,HEIGHT=800,800
window=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.init()
myfont=pygame.font.SysFont("regular",75)
chooseload=myfont.render("Choose to load: 1, 2 or 3",False,(0,0,0))
choosesave=myfont.render("Choose to save: 1, 2 or 3",False,(0,0,0))
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PURPLE = (128, 0, 128)
ORANGE= (255, 165, 0)
GREY = (128, 128, 128)
TURQUOISE = (64, 224, 208)
tilewidth=WIDTH//50
tileheight=HEIGHT//50
finding=False
orange=None
purple=None


def algorithim(l,start,end):
    count=0
    startindex=l[start[0]+start[1]*50]
    endindex=l[end[0]+end[1]*50]
    openset=queue.PriorityQueue()
    openset.put((0,count,startindex))
    camefrom={}
    g_score={Node:float("inf") for Node in l}
    f_score={Node:float("inf") for Node in l}
    f_score[startindex]=h(start,end)
    g_score[startindex]=0
    opensethashforqueue={startindex}
    while not openset.empty():
        events=pygame.event.get()
        for event in events:
            if event.type==pygame.QUIT:
                pygame.quit()
        current=openset.get()[2]
        opensethashforqueue.remove(current)
        if current==endindex:
            count=0
            while True:
                if camefrom[current]==startindex:
                    break
                camefrom[current].color=TURQUOISE
                count+=1
                current=camefrom[current]
            return True #DONE
        for neighbor in current.neighbors:
            temp_g_score=g_score[current]+1     #PLUS ONE CAN BE WEIGHTED
            if temp_g_score<g_score[neighbor]:
                camefrom[neighbor]=current
                g_score[neighbor]=temp_g_score
                f_score[neighbor]=temp_g_score+h((neighbor.col,neighbor.row),end)
                if neighbor not in opensethashforqueue:
                    count+=1
                    openset.put((f_score[neighbor],count,neighbor))
                    opensethashforqueue.add(neighbor)
                    if l[neighbor.col*50+neighbor.row].color!=PURPLE and l[neighbor.col*50+neighbor.row].color!=ORANGE:
                        l[neighbor.col*50+neighbor.row].color=GREEN
        for i in range(len(l)):
            l[i].draw()
        if current!=start:
            if l[current.col*50+current.row].color!=PURPLE and l[current.col*50+current.row].color!=ORANGE:
                l[current.col*50+current.row].color=RED
        pygame.display.update()
        time.sleep(wait)
    return False
wait=0
class Node:
    
    def __init__(s,row,col,color,fixed):
        s.row=row
        s.col=col
        s.color=color
        s.x=row*tilewidth
        s.y=col*tileheight
        s.wasclicked=False
        s.fixed=fixed
        s.neighbors=[]
    def draw(s):
        pygame.draw.rect(window,GREY,pygame.rect.Rect(s.x,s.y,tilewidth,tileheight))
        pygame.draw.rect(window,s.color,pygame.rect.Rect(s.x+0.5,s.y+0.5,tilewidth-1,tileheight-1))
    def clickedon(s,mousestate,mousepos,orange,purple):
        if mousestate[0]:
            if s.x<mousepos[0]<s.x+tilewidth:
                if s.y<mousepos[1]<s.y+tileheight:
                    if not s.wasclicked:
                        if not s.fixed:
                            if finding==False:
                                s.wasclicked=True
                                if s.color==WHITE:
                                    s.color=BLACK
                                elif s.color==BLACK:
                                    if orange==None:
                                        s.color=ORANGE
                                        orange=(s.row,s.col)
                                elif s.color==ORANGE:
                                    if purple==None:
                                        s.color=PURPLE
                                        purple=(s.row,s.col)
                                        orange=None
                                elif s.color==PURPLE:
                                    purple=None
                                    s.color=WHITE
        else:
            s.wasclicked=False
        if mousestate[2]:
            if s.x<mousepos[0]<s.x+tilewidth:
                if s.y<mousepos[1]<s.y+tileheight:
                    if not s.wasclicked1:
                        if not s.fixed:
                            if finding==False:
                                s.wasclicked1=True

                                if s.color==ORANGE:
                                        s.color=WHITE
                                        orange=None
                                elif s.color==PURPLE:
                                    purple=None
                                    s.color=WHITE
                                s.color=WHITE
                            
        else:
            s.wasclicked1=False
        return orange,purple
    def get_neighbors(s,l):
        if s.fixed:
            return []
        s.neighbors=[]
        index=s.col*50+s.row
        iznad=index-50
        ispod=index+50
        levo=index-1
        desno=index+1
        if l[iznad].color!=BLACK:
            s.neighbors.append(l[iznad])
        if l[ispod].color!=BLACK:
            s.neighbors.append(l[ispod])
        if l[levo].color!=BLACK:
            s.neighbors.append(l[levo])
        if l[desno].color!=BLACK:
            s.neighbors.append(l[desno])
        
lnodes=[]
def h(p1,p2):
    x1,y1=p1
    x2,y2=p2
    return abs(x1-x2)+abs(y1-y2)
for i in range(50):
    for j in range(50):
        if j==0 or j==49 or i==0 or i==49:
            lnodes.append(Node(j,i,BLACK,True))
        else:
            lnodes.append(Node(j,i,WHITE,False))
breaktrue=False
delete=True
output=None
holdinge=False
holdingl=False
while True:
    window.fill(YELLOW)
    
    events=pygame.event.get()
    for event in events:
        if event.type==pygame.QUIT:
            breaktrue=True
            break
    if breaktrue:
        break
    keys=pygame.key.get_pressed()
    if keys[pygame.K_ESCAPE]:
        break
    
    mousepos=pygame.mouse.get_pos()
    mousestate=pygame.mouse.get_pressed()
    if keys[pygame.K_SPACE] and not output and orange!=None and purple!=None:
        for i in range(len(lnodes)):
            lnodes[i].get_neighbors(lnodes)
        output=algorithim(lnodes,orange,purple)
        if output==False:
            time.sleep(7)
            lnodes=[]
            for i in range(50):
                for j in range(50):
                    if j==0 or j==49 or i==0 or i==49:
                        lnodes.append(Node(j,i,BLACK,True))
                    else:
                        lnodes.append(Node(j,i,WHITE,False))
                    orange=None
                    purple=None 
            output=None
    else:
        if output==True:
            if delete:
                time.sleep(7)
                lnodes=[]
                for i in range(50):
                    for j in range(50):
                        if j==0 or j==49 or i==0 or i==49:
                            lnodes.append(Node(j,i,BLACK,True))
                        else:
                            lnodes.append(Node(j,i,WHITE,False))
                        orange=None
                        purple=None
                output=None
    if keys[pygame.K_e]:
        if orange!=None and purple!=None and holdinge==False and output==None:
            s=""
            for i in range(len(lnodes)):
                if lnodes[i].color==WHITE:
                    s=s+"w"
                elif lnodes[i].color==BLACK:
                    s=s+"b"
                elif lnodes[i].color==ORANGE:
                    s=s+"o"
                else:
                    s=s+"p"
            
            
            while True:
                window.fill(BLUE)
                window.blit(choosesave,(WIDTH//2-choosesave.get_width()//2,choosesave.get_height()//2))
                events=pygame.event.get()
                for event in events:
                    if event.type==pygame.QUIT:
                        breaktrue=True
                        break
                if breaktrue:
                    break
                keys=pygame.key.get_pressed()

                if keys[pygame.K_1 ] or keys[pygame.K_2] or keys[pygame.K_3]:
                    with open("rememeber.json","rb") as f:
                        notloaded=f.read()
                        info=json.loads(notloaded.decode('utf-8'))
                        f.close()
                    if keys[pygame.K_1]:
                        info["1"]=s
                    elif keys[pygame.K_2]:
                        info["2"]=s
                    else:
                        info["3"]=s
                    with open("rememeber.json","wb") as f:
                        notdumped=json.dumps(info).encode('utf-8')
                        f.write(notdumped)
                        f.close()
                    break
                pygame.display.update()
            
        holdinge=True
    else:
        holdinge=False
    if keys[pygame.K_l] and not holdingl:
        holdingl=True
        need=None
        with open("rememeber.json","rb") as f:
            notloaded=f.read()
            info=json.loads(notloaded.decode('utf-8'))
            f.close()
        while True:
            window.fill(BLUE)
            window.blit(chooseload,(WIDTH//2-chooseload.get_width()//2,chooseload.get_height()//2))
            events=pygame.event.get()
            for event in events:
                if event.type==pygame.QUIT:
                    breaktrue=True
                    break
            if breaktrue:
                break
            keys=pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                break
            
            if keys[pygame.K_1 ] or keys[pygame.K_2] or keys[pygame.K_3]:
                if keys[pygame.K_1] and info["1"]!="":
                    need=info["1"]
                elif keys[pygame.K_2] and info["2"]!="":
                    need=info["2"]
                elif info["3"]!="":
                    need=info["3"]
                if need!=None:
                    lnodes=[]
                    orange=None
                    purple=None
                    for i in range(50):
                        for j in range(50):
                            current=None
                            if need[i*50+j]=="b":
                                current=BLACK
                            elif need[i*50+j]=="w":
                                current=WHITE
                            elif need[i*50+j]=="o":
                                current=ORANGE
                                orange=(j,i)
                            else:
                                purple=(j,i)
                                current=PURPLE
                            if i==0 or j==0 or i==49 or j==49:
                                lnodes.append(Node(j,i,current,True))
                            else:
                                lnodes.append(Node(j,i,current,False))
                            
                break
            pygame.display.update()
    else:
        holdingl=False
    for i in range(len(lnodes)):
        lnodes[i].draw()
        orange,purple = lnodes[i].clickedon(mousestate,mousepos,orange,purple)
        
        
    pygame.display.update()
    