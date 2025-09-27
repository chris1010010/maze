from tkinter import Tk, BOTH, Canvas
from window import Window
from line import Line
from point import Point
from cell import Cell
from maze import Maze

def main():
    print("Start")

    win = Window(800, 600)

    #win.draw_line(Line(Point(10,10), Point(100,100)), "blue")
    #cell1 = Cell(win)
    #cell2 = Cell(win)
    #cell1.draw(100,100, 150,150)
    #cell2.draw(150,100, 200,150)
    #cell1.draw_move(cell2, False)

    maze = Maze(10, 10, 10, 15, 30, 30, win)
    
    maze.solve()

    win.wait_for_close()

    print("End")

main()