
class Node():
    """Defines a node in the data structure
    """
    def __init__(self, state, parent, action):
        self.state = state
        self.parent = parent
        self.action = action

class StackFrontier():
    def __init__(self):
        self.frontier = []

    def add(self, node):
        """Adds a node to the frontier.
        Implements LIFO
        """
        self.frontier.append(node)

    def is_empty(self):
        return not len(self.frontier)

    def remove(self):
        if self.is_empty():
            raise Exception("Frontier is empty")
        node = self.frontier[-1]
        self.frontier = self.frontier[:-1]
        return node
    
    def contains_state(self, state):
        return any([s.state == state for s in self.frontier])
    
    def print(self):
        print(self.frontier)
    
class QueueFrontier(StackFrontier):
    def remove(self):
        if self.is_empty():
            raise Exception("Frontier is empty")
        node = self.frontier[0]
        self.frontier = self.frontier[1:]
        return node

class Maze():
    def __init__(self, filename):
        with open(filename) as f:
            contents = f.read()
            
        if contents.count("A") != 1:
            raise Exception("maze must have exactly one destination point")
        if contents.count("B") != 1:
            raise Exception("maze must have exactly one start point")
        
        #determine maze height and width
        contents = contents.splitlines()
        self.height = len(contents)
        self.width = max(len(line) for line in contents)
        print("Hel")
        #determines maze walls
        self.walls = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                try:
                    #False == no obstruction
                    if contents[i][j] == "A":
                        print("yee")
                        self.start = (i, j)
                        row.append(False)
                    elif contents[i][j] == "B":
                        self.goal = (i, j)
                        row.append(False)
                    elif contents[i][j] == " ":
                        row.append(False)
                    else: row.append(True)
                except IndexError:
                    row.append(False)
            self.walls.append(row)
        self.solution = None
        print(self.walls)
    
    def print(self):
        solution = self.solution[1] if self.solution is not None else None
        for i, row in enumerate(self.walls):
            for j, col in enumerate(row):
                if col:
                    print("#", end="")
                elif (i, j) == self.start:
                    print("A", end="")
                elif (i, j) == self.goal:
                    print("B", end="")
                elif solution is not None and (i, j) in solution:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()
        print()
        
    def neighbours(self, state):
        """To Determine the neighbours of each state/node

        Args:
            state (tupple): a single grid(row, col) on the maze

        Returns:
            Valid actions that can be made(valid nodes that can be moved to)
            depending on whether a free space is available not(an obstacle is)
        """
        row, col = state
        
        #All possible actions
        #Defines states/nodes that a state/node can move to. (valid actions of each node)
        candidates = [
            ("up", (row - 1, col)),
            ("down", (row + 1, col)),
            ("left", (row, col - 1)),
            ("right", (row, col  + 1)),
        ]
        
        #validate actions
        result = []
        for action, (r, c) in candidates:
            try:
                if not self.walls[r][c]:
                    result.append([action, (r, c)])
            except IndexError:
                continue
        #returns valid actions that a particular node can make/ move to
        return result
    
    def solve(self):
        """Finds a solution to maze, if one exists"""
        
        self.num_explored = 0
        
        start = Node(state=self.start, parent=None, action=None)
        # print(start.state)
        frontier = StackFrontier()
        frontier.add(start)
        # print(frontier.frontier[0].state)
        
        
        #Initialize an empty explored set
        self.explored = set()
        node = []
        #keep looping until solution found
        while True:
            #If nothing is left in frontier, then no path
            
            if frontier.is_empty():
                raise Exception("No solution!")
            #frontier.print()
            #Choose a node from the frontier
            node = frontier.remove()
            self.num_explored += 1
            
            #If node is the goal, then we have a solution
            
            if node.state == self.goal:
                actions = []
                cells = []
                
                while node.parent is not None:
                    actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                actions.reverse()
                cells.reverse()
                self.solution = (actions, cells)
                return
            #mark node as explored
            self.explored.add(node.state)
            
            #add neighbours to frontier
            for action, state in self.neighbours(node.state):
                if not frontier.contains_state(state) and state not in self.explored:
                    child = Node(state=state, parent=node, action=action)
                    frontier.add(child)
                    
            
        print("Number Explored: ", self.explored)
