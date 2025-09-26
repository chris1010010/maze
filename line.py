class Line:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2

    def draw(self, canvas, color):
        #print(f"Line(({self.p1.x}, {self.p1.y}), ({self.p2.x}, {self.p2.y}))")
        canvas.create_line(self.p1.x, self.p1.y, self.p2.x, self.p2.y, 
                           fill=color, width=2
        )