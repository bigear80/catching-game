import pyautogui,pgzrun,random
print(pyautogui.size())
WIDTH,HEIGHT=pyautogui.size()
TITLE='catch the monsters'
skeleton = Actor('skeleton')
wizard = Actor('wizard')
minitaur = Actor('minitaur')
monster = Actor('monster 1')
def pose(actor):
    actor.pos= random.randint(0,WIDTH-50), random.randint(0,HEIGHT-50)

pose(wizard)
pose(minitaur)
pose(skeleton)
pose(monster)
def draw():
    screen.blit('background.png',(0,0))
    wizard.draw()
    minitaur.draw()
    skeleton.draw()
    monster.draw()
def update():
    if keyboard.up:
        skeleton.y-=20
pgzrun.go()