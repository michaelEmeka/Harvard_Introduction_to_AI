from Djkstra import Terrain
import sys




if __name__ == "__main__":
    filename = "assets/" + sys.argv[1]
    terrain = Terrain(filename)
    print("Maze: ", sys.argv[1])
    # terrain.print("terr")
    terrain.get_cost_f()
    terrain.print("cost")
    terrain.solve()
    print("Solution: ")
    terrain.print("terr")
    # terrain.print("heur")
