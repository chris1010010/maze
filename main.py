from tkinter import Tk, BOTH, Canvas
from window import Window
from line import Line
from point import Point

def main():
    print("Start")

    win = Window(800, 600)

    win.draw_line(Line(Point(10,10), Point(100,100)), "blue")

    win.wait_for_close()

    print("End")

main()