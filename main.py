from collections import deque
import heapq
import time
class obstacle_avoiding_agent():
    def __init__(self) -> None:
        self.grid = []
        self.length = 0
        self.width = 0
        self.destination= 0
        
        return

    def generate_2d_grid(self, length, width):
        self.length = length
        self.width = width
        obstacle_count = input("How many obstacles do you want to add?")
        for i in range(0, length):
            self.grid.append([])
            for j in range(0, width):
                self.grid[i].append(1)

        for i in range(0, length):
            print(self.grid[i])
        points = []
        for i in range(0, int(obstacle_count)):
            print(f"Obstacle {i+1} location\n")
            x_location = input("Enter x point") # select from 1-10 , not from 0-9
            y_location = input("Enter y point")
            point = {"x_location": int(x_location) - 1, "y_location": int(y_location) - 1}
            points.append(point)

        for i in range(0, len(points)):
            x_point = points[i]["x_location"]
            y_point = points[i]["y_location"]
            self.grid[x_point][y_point] = int("0")
            

        for i in range(0, length):
            print(self.grid[i])



        return
    def bfs_wrapper(self):
        start = (int(input("BFS start x: ")) - 1, int(input("BFS start y: ")) - 1)
        goal = (int(input("BFS goal x: ")) - 1, int(input("BFS goal y: ")) - 1)
        
        result = agent.bfs(start, goal)
        if result is None:
            print("BFS: no path found")
        else:
            path, expanded = result
            print("BFS path:", [(x + 1, y + 1) for x, y in path])
            print("Path length (steps):", len(path) - 1)
            print("Nodes expanded:", expanded)
        
            shown = [row[:] for row in agent.grid]
            for x, y in path:
                shown[x][y] = "*"
            for row in shown:
                print(row)

        return
    def bfs(self, start, goal):
        rows = len(self.grid)
        cols = len(self.grid[0])

        # first check start and goal are inside the grid and not on an obstacle, otherwise bfs makes no sense
        for (x, y) in (start, goal):
            if not (0 <= x < rows and 0 <= y < cols):
                print("Start/goal is outside the grid")
                return None
            if self.grid[x][y] == "0":
                print("Start/goal is on an obstacle")
                return None

        # queue = cells waiting to be checked. i use a queue so closer cells get checked first, that's why bfs gives the shortest path
        # visited so i dont add the same cell twice, parent so i remember where i came from
        queue = deque([start])
        visited = {start}
        parent = {start: None}
        expanded = 0

        while queue:
            current = queue.popleft()
            expanded += 1

            if current == goal:
                # reached the goal. now go backwards using parent till start, then reverse it to get the path
                path = []
                while current is not None:
                    path.append(current)
                    current = parent[current]
                path.reverse()
                return path, expanded

            # look at the 4 neighbours. only add if inside grid, not an obstacle and not visited before
            x, y = current
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nx, ny = x + dx, y + dy
                if (0 <= nx < rows and 0 <= ny < cols
                        and self.grid[nx][ny] != "0"
                        and (nx, ny) not in visited):
                    visited.add((nx, ny))
                    parent[(nx, ny)] = current
                    queue.append((nx, ny))

        return None

    def a_star(self, st_x, st_y, destination): # index starting from 0 | destination is a python list containing x coordinate and y coordinate
        open_list = []
        closed_list = []
        path_cost = 0
        self.destination = destination
        start_cell = self.grid[st_x][st_y]
        if start_cell == "0":
            print("Start cell invalid")
            return
        reached_destination = False
        #setting up point for starting of open list
        point = [st_x, st_y]
        f_n = self._manhattan_dist(point[0], self.destination[0], point[1], self.destination[1])
        g = 0
        parent = []
        heapq.heappush(open_list, (f_n, point, g, parent))
        
        # while loop
        parent_of_dest = []
        while reached_destination != True:
            print("open-list: ", open_list)
            print("closed-list: ", closed_list)
            #time.sleep(1)
            
        #find point with least fn value
            fn_value, point, point_g, parent_g= heapq.heappop(open_list)
        # get neighbours
            neighbours = self._get_neighbours(point[0], point[1])
            print("Explored neighbours: ", neighbours)
            for nb in neighbours:
                if nb == self.destination:
                    reached_destination = True
                    print("destination reached at: ", nb)
                    parent_of_dest = point
                    break
                else:
                    nb_g = point_g + 1
                    nb_parent = point
                    fn_nb_value = nb_g + self._manhattan_dist(nb[0], self.destination[0],nb[1], self.destination[1])
                    in_openlist = False
                    in_closedlist = False
                    for priority, seen, g, prnt in open_list:
                        if seen == nb:
                            if priority <= fn_nb_value:
                                in_openlist = True
                                break
                    
                    for priority, seen, g, prnt in closed_list:
                        if seen == nb:
                            if priority <= fn_nb_value:
                                in_closedlist = True
                                break
                    if not in_openlist and not in_closedlist:
                        print("Pushing: ", nb)
                        heapq.heappush(open_list, (fn_nb_value, nb, nb_g, nb_parent))


            
            closed_list.append((fn_value, point, point_g, parent_g))
            print("pushing to closed list: ", point)
        reached_base_parent = False
        curr_parent = parent_of_dest
        path = [self.destination, parent_of_dest]
        while reached_base_parent != True:
            for priority, seen, g, prnt in closed_list:
                if curr_parent == seen:
                    curr_parent = prnt
                    path.append(curr_parent)
                    if curr_parent == []:
                        reached_base_parent = True
                    break
        print(path)

        return path

    def _get_neighbours(self, x_pt, y_pt):
        neighbours = []

        # left and top 
        if y_pt != 0 and self.grid[x_pt][y_pt-1] != 0:
            point = [x_pt, y_pt-1]
            neighbours.append(point)
        if x_pt != 0 and self.grid[x_pt-1][y_pt] != 0:
            point = [x_pt-1, y_pt]
            neighbours.append(point)

        # right and bottom
        if y_pt != self.width-1 and self.grid[x_pt][y_pt+1] != 0:
            point = [x_pt, y_pt+1] 
            neighbours.append(point)
        if x_pt != self.length-1 and self.grid[x_pt + 1][y_pt] != 0:
            point = [x_pt+1, y_pt]
            neighbours.append(point)

        return neighbours

    def _get_fn_value_of_neighbours(self, neighbours_list, path_cost):
        f_n_list = []
        #calculate manhattan distance
        for neighbour in neighbours_list:
            m_distance = self._manhattan_dist(neighbour[0],  self.destination[0], neighbour[1],self.destination[1])
            g_n = path_cost
            f_n = g_n + m_distance #m_distance is heuristic
            f_n_list.append(f_n)
            print("fn list: ", f_n_list)
        return f_n_list
    
    def _manhattan_dist(self, x1, x2, y1, y2):
        m_dist = abs(x1 - x2) + abs(y1 - y2)
        return m_dist

    def print_path(self, path):
        for node in path:
            if node == []:
                break
            self.grid[node[0]][node[1]] = "#"
        for i in range(0, self.length):
            print(self.grid[i])
       
        
agent = obstacle_avoiding_agent()
agent.generate_2d_grid(10,10)
dest = [9,9]
path = agent.a_star(0,0,dest)
# take start and goal from user, run bfs and show the path on the grid with *
agent.print_path(path)