class Agent():
    def __init__(self, agent_type):
        self.type = agent_type

class Board():
    def __init__(self, filename):
        with open(filename) as f:
            contents = f.read()
            if not contents:
                raise Exception("File empty!")
        contents = contents.splitlines
        if len(row for row in contents) != 3:
            raise Exception("There should exist exactly 3 rows in this file!")
        for row in contents:
            if len(row) != 3:
                raise Exception("Each row should have exactly 3 elements!")
        self.board = contents
        

    def player(self, state):
        """player turn function"""
        nX = nO = 0
        for row in self.contents:
            nX += row.count("X")
            nO += row.count("O")

    def action(self, state):
        """action"""
        pass

    def minimax(self, state):
        """minimax algorithm"""
