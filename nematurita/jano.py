import tkinter as tk
import datetime

win = tk.Tk()
win.title('digi hodinky')
canvas = tk.Canvas(win, height=500, width=1000, bg='white')
canvas.pack()


class Palicka:
    def __init__(self, canvas, x, y, dx, dy, color):
        self.id = canvas.create_rectangle(x, y, x + dx, y + dy, fill=color, outline=color)
        if dx > dy:
            self.id = canvas.create_polygon(x-dy//2, y +dy//2,x,y,x+dx//2,y+dy//2,x+dx,y+dy,x,y+dy)
        self.canvas = canvas

    def on(self):
        self.canvas.itemconfig(self.id, state='normal')

    def off(self):
        self.canvas.itemconfig(self.id, state='hidden')

class Segment:
    def __init__(self, canvas, x, y, s, b, color):
        self.sticks = [
            Palicka(canvas, x + s, y, b, s, color),                     
            Palicka(canvas, x + s + b, y + s, s, b, color),             
            Palicka(canvas, x + s, y + s + b, b, s, color),             
            Palicka(canvas, x, y + s, s, b, color),                    
            Palicka(canvas, x + b + s, y + b + s + s, s, b, color),     
            Palicka(canvas, x, y + b + s + s, s, b, color),             
            Palicka(canvas, x + s, y + b + b + s + s, b, s, color),
        ]
        self.canvas = canvas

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
        elif number == 1:
            self.hideall()
            self.sticks[1].on()
            self.sticks[4].on()
        elif number == 2:
            self.showall()
            self.sticks[3].off()
            self.sticks[4].off()
        elif number == 3:
            self.showall()
            self.sticks[3].off()
            self.sticks[5].off()
        elif number == 4:
            self.showall()
            self.sticks[0].off()
            self.sticks[5].off()
            self.sticks[6].off()
        elif number == 5:
            self.showall()
            self.sticks[1].off()
            self.sticks[5].off()
        elif number == 6:
            self.showall()
            self.sticks[1].off()
        elif number == 7:
            self.hideall()
            self.sticks[0].on()
            self.sticks[1].on()
            self.sticks[4].on()
        elif number == 8:
            self.showall()
        elif number == 9:
            self.showall()
            self.sticks[5].off()

def update():
    seg_h1 = Segment(canvas, 20, 100, 20, 80, 'green')
    seg_h2 = Segment(canvas, 170, 100, 20, 80, 'green')

    seg_m1 = Segment(canvas, 340, 100, 20, 80, 'green')
    seg_m2 = Segment(canvas, 490, 100, 20, 80, 'green')

    seg_s1 = Segment(canvas, 630, 100, 20/2, 80/2, 'green')
    seg_s2 = Segment(canvas, 700, 100, 20/2, 80/2, 'green')

    canvas.create_oval(295, 165, 315, 185, fill='green', outline='green')
    canvas.create_oval(295, 245, 315, 265, fill='green', outline='green')
    
    now = datetime.datetime.now()
    hodiny = now.strftime('%H')
    minuty = now.strftime('%M')
    sekundy = now.strftime('%S')

    seg_h1.show(int(hodiny[0]))
    seg_h2.show(int(hodiny[1]))

    seg_m1.show(int(minuty[0]))
    seg_m2.show(int(minuty[1]))

    seg_s1.show(int(sekundy[0]))
    seg_s2.show(int(sekundy[1]))

    win.after(1000, update)

update()
win.mainloop()