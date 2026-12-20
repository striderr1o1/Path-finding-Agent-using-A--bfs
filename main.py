
class obstacle_avoiding_agent():
    def __init__(self) -> None:
        self.grid = []
        return

    def generate_2d_grid(self, length, width):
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
            x_location = input("Enter x point")
            y_location = input("Enter y point")
            point = {"x_location": int(x_location) - 1, "y_location": int(y_location) - 1}
            points.append(point)

        for i in range(0, len(points)):
            x_point = points[i]["x_location"]
            y_point = points[i]["y_location"]
            self.grid[x_point][y_point] = "0"
            

        for i in range(0, length):
            print(self.grid[i])



        return

    def bfs():
        return

    def a_star(st_x, st_y):
        visited = []
        start_cell = self.grid[st_x][st_y]
        if start_cell == "0":
            print("Start cell invalid")
            break

        # get neighbours
        return


agent = obstacle_avoiding_agent()
agent.generate_2d_grid(10,10)

