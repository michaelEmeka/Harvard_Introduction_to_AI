
# Defines several AI agents in form of maze solving search algoritms
Usage:
-import Terrain Class from the required modules
-Terrain class takes in a maze or terrain .txt filename argument for object initialization from assets folder, as passed via command line argument

## Terrain Methods:
### Djkstra:
init(): creates agent
get_cost_f(): computes cost function(distance of each node from start node) for the terrain/maze and stores data in self.cost object variable
solve(): solves terrain/maze and stores solution in self.solution object variable
print(): prints terrain ("terr") or each node represented by cost ("cost")


### GBFS(Gready Best First Search):
init(): creates agent
get_heuristic_f(): computes heuristic function(distance of each node from goal node) for the terrain/maze and stores data in self.manhattan_d object variable
solve(): solves terrain/maze and stores solution in self.solution object variable
print(): prints terrain ("terr") or each node represented by heuristics ("heur")


### A_star(A*):
init(): creates agent
evaluation_function(): computes heuristic function(manhattan distance of each node from goal node) and cost function(manhattan distance of each node from start node) for the terrain/maze and stores data in self.evaluation object variable
solve(): solves terrain/maze and stores solution in self.solution object variable
print(): prints terrain ("terr") or each node represented by heuristics ("heur") or cost("cost") or evaluation("eval") values

### Maze.py:
Implements DFS(Depth First Search) and BFS(Breadth First Search) algorithms