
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

    def bfs(self):
        return

    def a_star(self, st_x, st_y, destination): # index starting from 0 | destination is a python list containing x coordinate and y coordinate
        visited = []
        path_cost = 0
        self.destination = destination
        start_cell = self.grid[st_x][st_y]
        if start_cell == "0":
            print("Start cell invalid")
            return
        reached_destination = False
        point = [st_x, st_y]
        while reached_destination != True:
            if self.destination in visited:
                reached_destination = True
                break
        # get neighbours
            neighbours = self._get_neighbours(point[0], point[1])
            fn_value_of_nb = self._get_fn_value_of_neighbours(neighbours, path_cost)
            smallest_fn_value = min(fn_value_of_nb)
            index_of_smallest_fn = fn_value_of_nb.index(smallest_fn_value)
            selected_neighbour = neighbours[index_of_smallest_fn]
            if selected_neighbour not in visited:
                point = [selected_neighbour[0], selected_neighbour[1]]
                visited.append(selected_neighbour)
                path_cost=+1

            print(visited)
            print(path_cost)

            #reached_destination = True
        
        # get f(n) value of each neighbor
        # select neightbor with lowest fn value
        # track path cost 
        return

    def _get_neighbours(self, x_pt, y_pt):
        neighbours = []

        # left and top 
        if y_pt != 0 & self.grid[x_pt][y_pt-1] != '0':
            point = [x_pt, y_pt-1]
            neighbours.append(point)
        if x_pt != 0 & self.grid[x_pt-1][y_pt] != '0':
            point = [x_pt-1, y_pt]
            neighbours.append(point)

        # right and bottom
        if y_pt != self.width-1 & self.grid[x_pt][y_pt+1] != '0':
            point = [x_pt, y_pt+1] 
            neighbours.append(point)
        if x_pt != self.length-1 & self.grid[x_pt + 1][y_pt] != '0':
            point = [x_pt+1, y_pt]
            neighbours.append(point)

        return neighbours

    def _get_fn_value_of_neighbours(self, neighbours_list, path_cost):
        f_n_list = []
        #calculate manhattan distance
        for neighbour in neighbours_list:
            m_distance = abs(neighbour[0] - self.destination[0]) + abs(neighbour[1] - self.destination[1])
            g_n = path_cost
            f_n = g_n + m_distance #m_distance is heuristic
            f_n_list.append(f_n)

        return f_n_list

agent = obstacle_avoiding_agent()
agent.generate_2d_grid(10,10)
dest = [9,9]
agent.a_star(0,0, dest)
