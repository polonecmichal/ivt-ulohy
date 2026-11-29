import tkinter as tk 
import datetime

win = tk.Tk()
win.title('digi hodinky')
canvas = tk.Canvas(win, height=500, width=1000, bg='white')
canvas.pack()

class Palicka:
    def __init__(self, canvas, x,y,dx,dy, color):
        self.id = canvas.create_rectangle(x,y,x+dx,y+dy, fill = color)
        self.canvas = canvas
    def on(self):
        self.canvas.itemconfig(self.id, state = 'normal')

    def off(self):
        self.canvas.itemconfig(self.id, state = 'hidden')

p1 = Palicka(canvas,10,10,50,10, 'red')
p2 = Palicka(canvas,200,200,10,50, 'blue')
p2.off()

class Segment:
    def __init__(self,canvas,x,y,s,b,color):
        self.sticks = []
        self.sticks.append(Palicka(canvas, x+s,y,b,s,color))
        self.sticks.append(Palicka(canvas, x+s+b,y+s,s,b,color))
        self.sticks.append(Palicka(canvas, x+s,y+s+b,b,s,color))
        self.sticks.append(Palicka(canvas, x,y+s,s,b,color))
        self.sticks.append(Palicka(canvas, x+b+s,y+b+s+s,s,b,color))
        self.sticks.append(Palicka(canvas, x,y+b+s+s,s,b,color))
        self.sticks.append(Palicka(canvas, x+s,y+b+b+s+s,b,s,color))
        self.canvas =canvas
    def showall(self):
        for s in self.sticks:
            s.on()
    def hideall(self):
        for s in self.sticks:
            s.off()

    def show(self, number):
        if number == 0:
            self.showall()
            self.sticks[2].off()
            self.sticks[3].on()
        elif number == 1 :
            self.hideall()
            self.sticks[1].on()
            self.sticks[4].on()
        elif number == 2 :
            self.showall()
            self.sticks[4].off()
            self.sticks[3].off()
        elif number == 3 :
            self.showall()
            self.sticks[3].off()
            #self.sticks[6].off()
            self.sticks[5].off()

        elif number == 4:
            self.showall()
            self.sticks[5].off()
            self.sticks[6].off()
            self.sticks[0].off()
        elif number == 5 :
            self.showall()
            self.sticks[1].off()
            self.sticks[3].off()
        elif number == 6 :
            self.showall()
            self.sticks[1].off()
        elif number == 7 :
            self.hideall()
            self.sticks[0].on()
            self.sticks[1].on()
            self.sticks[4].on()
        elif number == 8 :
            self.showall()
        else:
            self.showall()
            self.sticks[5].off()

x = str(datetime.datetime.now())
print(x)
x = x.split()
hodiny = x[1][:2]
minuty = x[1][3:5]
sekundy = x[1][6:8]

#sekundy
Segment6 = Segment(canvas,750,100,20,80,'green')
Segment5 = Segment(canvas,600,100,20,80,'green')
#minuty
Segment4 = Segment(canvas,450,100,20,80,'green')
Segment3 = Segment(canvas,300,100,20,80,'green')
#Hodiuny
Segment2 = Segment(canvas,150,100,20,80,'green')
Segment = Segment(canvas,0,100,20,80,'green')

#sekundy
Segment5.show(int(sekundy[0]))
Segment6.show(int(sekundy[1]))
#minut:
Segment4.show(int(minuty[1]))
Segment3.show(int(minuty[0]))
#hodiny:
Segment2.show(int(hodiny[1]))
Segment.show(int(hodiny[0]))
while True:
    win.update()
    win.mainloop()