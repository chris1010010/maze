from cell import Cell
import time, random

class Maze:

    def __init__(
        self,
        x1,
        y1,
        num_rows,
        num_cols,
        cell_size_x,
        cell_size_y,
        win = None,
        seed = None
    ):
        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.win = win
        self.__cells = []
        self.__create_cells()
        self.__break_entrance_and_exit()
        if seed:
            random.seed(seed)
        self.__break_walls_r(0,0)
        self.__reset_cells_visited()

    def solve(self):
        return self.__solve_r(0, 0)

    def __create_cells(self):
        for i in range(0, self.num_cols):
            row = []
            for j in range(0, self.num_rows):
                cell = Cell(self.win)
                row.append(cell)
            self.__cells.append(row)
        for i in range(0, self.num_cols):
            for j in range(0, self.num_rows):
                self.__draw_cell(i, j)
            

    def __draw_cell(self, i, j):
        self.__cells[i][j].draw(self.x1 + i * self.cell_size_x, self.y1 + j * self.cell_size_y,
                                self.x1 + (i+1) * self.cell_size_x, self.y1 + (j+1) * self.cell_size_y)
        if self.win != None:
            self.__animate()
    
    def __animate(self):
        if self.win != None:
            self.win.redraw()
        time.sleep(0.05)

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[-1][-1].has_bottom_wall = False
        self.__draw_cell(self.num_cols-1, self.num_rows-1)

    def __break_walls_r(self, i, j):
        cell = self.__cells[i][j]
        cell.visited = True
        while 1:
            to_visit = self.getUnvistitedNeighbourPositions(i, j, False)
            if len(to_visit) == 0:
                self.__draw_cell(i, j)
                return
            next_cell_pos = to_visit[random.randrange(len(to_visit))]
            next_cell = self.__cells[next_cell_pos[1]][next_cell_pos[2]]
            if next_cell_pos[0] == "left":
                cell.has_left_wall = False
                next_cell.has_right_wall = False
            elif next_cell_pos[0] == "right":
                cell.has_right_wall = False
                next_cell.has_left_wall = False
            elif next_cell_pos[0] == "top":
                cell.has_top_wall = False
                next_cell.has_bottom_wall = False
            elif next_cell_pos[0] == "bottom":
                cell.has_bottom_wall = False
                next_cell.has_top_wall = False
            self.__break_walls_r(next_cell_pos[1], next_cell_pos[2])

    def getUnvistitedNeighbourPositions(self, i, j, checkWalls):
        neighbours = []
        #Left
        if i > 0 and not self.__cells[i-1][j].visited and (not checkWalls or not self.__cells[i][j].has_left_wall):
            neighbours.append(("left", i-1, j))
        #Right
        if i < self.num_cols - 1 and not self.__cells[i+1][j].visited and (not checkWalls or not self.__cells[i][j].has_right_wall):
            neighbours.append(("right", i+1, j))
        #Top
        if j > 0 and not self.__cells[i][j-1].visited and (not checkWalls or not self.__cells[i][j].has_top_wall):
            neighbours.append(("top", i, j-1))
        #Bottom
        if j < self.num_rows - 1 and not self.__cells[i][j+1].visited and (not checkWalls or not self.__cells[i][j].has_bottom_wall):
            neighbours.append(("bottom", i, j+1))
        return neighbours

    def __reset_cells_visited(self):
        for i in range(0, self.num_cols):
            for j in range(0, self.num_rows):
                self.__cells[i][j].visited = False

    def __solve_r(self, i, j):
        self.__animate()
        cell = self.__cells[i][j]
        cell.visited = True
        if i == self.num_cols - 1 and j == self.num_rows - 1:
            return True
        to_visit = self.getUnvistitedNeighbourPositions(i, j, True)
        for other_cell_pos in to_visit:
            other_cell = self.__cells[other_cell_pos[1]][other_cell_pos[2]]
            cell.draw_move(other_cell)
            res = self.__solve_r(other_cell_pos[1], other_cell_pos[2])
            if res:
                return True
            cell.draw_move(other_cell, True)
        return False
