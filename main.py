from tkinter import Tk, BOTH, Canvas
from window import Window

def main():
    print("Start")

    win = Window(800, 600)
    win.wait_for_close()

    print("End")

main()