# Greedy Best First Search
# Informed Search


class Node:
    def __init__(self, state, parent, action):
        """Initializes a new node

        Args:
            state (coordinate(row, col)): cdefines the row and column position of the node
            parent (node): defines the node that current node originates from
            action (string):stores string of chosen action taken by parent node
        """
        self.state = state
        self.parent = parent
        self.action = action


class PriorityQueue:
    def __init__(self):
        self.frontier = []

    def add(self, node):
        self.frontier.append(node)

    def remove(self):
        node = self.frontier[0]
        self.frontier = self.frontier[1:]
        return node

    def is_empty(self):
        return not len(self.frontier)

    def contains_state(self, node):
        return any([x == node for x in self.frontier])


class Terrain:
    def __init__(self, filename):
        with open(filename) as f:
            contents = f.read()
        if contents.count("A") != 1:
            raise Exception("Terain can only have one start point.")
        if contents.count("B") != 1:
            raise Exception("Destination point can only be one.")
        contents = contents.splitlines()
        self.height = len(contents)
        print("height: " + str(self.height))
        self.width = max([len(x) for x in contents])
        self.walls = []
        try:
            for i in range(0, self.height):
                row = []
                for j in range(self.width):
                    if contents[i][j] == "A":
                        self.start = (i, j)
                        row.append(False)
                    elif contents[i][j] == "B":
                        self.end = (i, j)
                        row.append(False)
                    elif contents[i][j] == " ":
                        row.append(False)
                    else:
                        row.append(True)
                self.walls.append(row)
        except Exception as e:
            print(e)

        print("self.walls[-1]", self.walls[-1])
        self.solution = None

    def get_cost_f(self):
        self.cost = []
        # cs_start = self.start[0] + self.start[1]
        # print("cs_start: ", md_start)
        for i, row in enumerate(self.walls):
            cs_row = []
            for j, col in enumerate(row):
                if not self.walls[i][j]:
                    cs_row.append(abs(self.start[0] - i) + abs(self.start[1] - j))
                else:
                    cs_row.append("#")
            self.cost.append(cs_row)

    def get_cost(self, node):
        return self.cost[node.state[0]][node.state[1]]

    def get_heuristic_f(self):
        self.manhattan_d = []
        for i, row in enumerate(self.walls):
            md_row = []
            for j, col in enumerate(row):
                if not self.walls[i][j]:
                    md_row.append(abs(self.end[0] - i) + abs(self.end[1] - j))
                else:
                    md_row.append("#")
            self.manhattan_d.append(md_row)

    def get_manhattan_d(self, node):
        return self.manhattan_d[node.state[0]][node.state[1]]

    def get_evaluation(self, node):
        self.evaluation = self.get_manhattan_d(node) + self.get_cost(node)
        return self.evaluation

    # @staticmethod
    def evaluation_function(self):
        self.get_heuristic_f()
        self.get_cost_f()

        self.evaluation = []

        for i, row in enumerate(self.walls):
            ev_row = []
            for j, col in enumerate(row):
                if not self.walls[i][j]:
                    # Evaluation function is the sum of cost and heuristic
                    ev_row.append(self.cost[i][j] + self.manhattan_d[i][j])
                else:
                    ev_row.append("#")
            self.evaluation.append(ev_row)

    def print(self, typ):
        solution = self.solution[1] if self.solution is not None else None
        if typ == "terr":
            for i, row in enumerate(self.walls):
                for j, col in enumerate(row):
                    # print(i, j)
                    if col:
                        print("#", end="")
                    elif (i, j) == self.start:
                        print("A", end="")
                    elif (i, j) == self.end:
                        print("B", end="")
                    elif solution is not None and (i, j) in solution:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()
            print()
        if typ == "heur":
            for i, row in enumerate(self.manhattan_d):
                for j, col in enumerate(row):
                    print(col, end="")
                print()
            print()

        if typ == "cost":
            for i, row in enumerate(self.cost):
                for j, col in enumerate(row):
                    print(col, end="")
                print()
            print()

        if typ == "eval":
            for i, row in enumerate(self.evaluation):
                for j, col in enumerate(row):
                    print(col, end="")
                print()
            print()

    def neighbours(self, state):
        # state is a tupple of current node coordinate
        row, col = state

        actions = [
            ("up", (row - 1, col)),
            ("down", (row + 1, col)),
            ("left", (row, col - 1)),
            ("right", (row, col + 1)),
        ]

        valid_actions = []

        for action, (row, col) in actions:
            try:
                if not self.walls[row][col] and row != -1:
                    # row != -1 as -1 index would refer to last row of self.walls
                    valid_actions.append((action, (row, col)))
            except IndexError:
                continue
        return valid_actions

    def solve(self):
        self.num_explored = 0
        frontier = PriorityQueue()
        start = Node(self.start, None, None)
        frontier.add(start)

        self.explored = set()
        node = []

        while True:
            # check till a solution is found and state == goal state coordinate

            if frontier.is_empty():
                raise Exception("Solution not found")

            node = frontier.remove()
            self.num_explored += 1

            if node.state == self.end:
                actions = []
                cells = []

                while node.parent is not None:
                    actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                actions.reverse()
                cells.reverse()
                self.solution = (actions, cells)
                print(self.solution)
                return

            self.explored.add(node.state)
            # print(self.cost[node.state[0]][node.state[1]])
            # add neighbours to frontier
            for action, state in self.neighbours(node.state):
                if not frontier.contains_state(state) and state not in self.explored:
                    frontier.add(Node(state, node, action))
            # sort frontier candidates from current itteration
            frontier.frontier.sort(reverse=False, key=self.get_evaluation)
            for n in frontier.frontier:
                # print(n.state)
                pass
