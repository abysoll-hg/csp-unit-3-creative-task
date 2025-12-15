from cmu_graphics import *
from random import randint
app.background = "salmon"
app.birdColors = ["red","orange","yellow","green","blue","magenta","purple","limeGreen"]
Line(200,0,200,400)
Line(0,200,400,200)
Label("Change bird color", 100,100,size=25)
Label("Rotate bird",300,300,size=25)
Label("Hide/Show Bird &",100,300,size=25)
Label("Change bg color",100,325,size=25)
Label("Fly!",300,100,size=25)
Label("(Press again to stop)",300,125,size=15)
app.flying = False
app.bird = Group(
    Circle(200,200,35,fill="red"),
    Circle(175,175,25,fill="red"),
    Circle(170,170,5,fill="yellow"),
    Polygon(120,175,160,160,150,180),
    Line(190,230,190,260,lineWidth=10),
    Line(215,230,215,260,lineWidth=10)
    )
app.wings = Polygon(210,170,220,130,270,120)
app.i = 0
def onMousePress(mx,my):
    if not app.flying:
        if mx < 200 and my < 200:
            for birdPart in app.bird:
                birdPart.fill = app.birdColors[app.i-1]
                app.i += 1
                app.i %= len(app.birdColors) - 1
            app.wings.fill = app.birdColors[randint(0,len(app.birdColors)-1)]
        elif mx > 200 and my > 200:
            app.bird.rotateAngle += 90
        elif mx < 200 and my > 200:
            app.background = rgb(randint(0,255),randint(0,255),randint(0,255))
            if app.bird.visible:
                app.bird.visible = False
                app.wings.visible = False
            else:
                app.bird.visible = True
                app.wings.visible = True
    if mx > 200 and my < 200:
        if app.flying:
            app.flying = False
            app.wings.visible = False
        else:
            app.flying = True
            app.wings.visible = True
            app.wings.centerY = app.bird.centerY - 50
def onStep():
    if app.flying:
        app.bird.centerY -= 5
        app.wings.centerY -= 5
        app.bird.rotateAngle = 0
    elif not app.flying:
        app.bird.centerY = 200
        app.wings.visible = False
    if app.bird.centerY < 25:
        app.bird.centerY = 375
        app.wings.centerY = 325
def onMouseRelease(mx,my):
    pass
cmu_graphics.run()