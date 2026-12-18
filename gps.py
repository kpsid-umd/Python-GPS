"""Create routes between cities on a map.
Siddharth Padithaya
Assignment: gps.py - Homework 1, INST326
Date: 3/14/2026
Honor Code: I pledge on my honor that I have not given or received any unauthorized assistance on this assignment.
"""
import sys
import argparse

# Your implementation of City, Map, bfs, and main go here.
class City:
    """
    A class for the City object that has the name and dictionary of neighboring cities.
    Attributes:
    name(str): the name of the city
    neighbors(dictionary): a dictionary with neighboring city as the key and tuple as the value. It consists of distance and interstate between the city and neighboring city.
    """
    def __init__(self, name):
        """
        Creates a city object with a name and creates an empty dictionary to keep the neighboring cities.
        Args:
            name(str): name of the city
        Returns:
            None
        Side Effects:
            Creates a city object with a name and creates an empty dictionary to save the neighboring cities.
        """
        self.name = name
        self.neighbors = {}

    def __repr__(self):
        """
        Returns the name of the city when the city object is called.
        Args:
            None
        Returns:
            self.name(str): the name of the city
        Side Effects:
            None
        """
        return self.name
    
    def add_neighbor(self, neighbor, distance, interstate):
        """
        Adds the neighbor if the city, distance, and interstate to the neighbors dictionary.
        Args:
            neighbor(city): the neighbor of the city
            distance(int): the distance between the city and the neighbor
            interstate(str): the interstate between the city and the neighbor
        Returns:
            None
        Side Effects: 
            Adds neighbor, distance, and interstate to the neighbors dictionary.
        """
        if neighbor not in self.neighbors:
            self.neighbors[neighbor] = (distance, interstate)

        if self not in neighbor.neighbors:
            neighbor.neighbors[self] = (distance, interstate)

class Map:
    """ 
    A class for the Map object that has a list of cities and the relationship between each cities.
    Attributes:
        cities(list): a list of cities in the map

    """

    def __init__(self, relationships):
        """
        Creates a map object with cities and the relationships between the cities.
        Args:
            relationships(dictionary): a dictionary with the key being city and the value being a list of tuples.
        Returns:
            None
        Side Effects:
            Creates a map object with cities and the relationships between the cities.
        """
        self.cities = []

        for city_name,neighbors_list in relationships.items():
            found = False
            for city in self.cities:
                if city.name == city_name:
                    found = True
                    break
            if not found:
                self.cities.append(City(city_name))
            city_index = None
            for i, city in enumerate(self.cities):
                if city.name == city_name:
                    city_index = i
                    break
            for neighbor_name, distance, interstate in neighbors_list:
                neighbor_index = None
                for i, city in enumerate(self.cities):
                    if city.name == neighbor_name:
                        neighbor_index = i
                        break
                if neighbor_index is None: #Checks if the neighbor city is already inside the cities list. If it isnt, then it creates one inside the cities list.
                    self.cities.append(City(neighbor_name))
                    neighbor_index = len(self.cities) - 1
                self.cities[city_index].add_neighbor(self.cities[neighbor_index], distance, str(interstate))


    def __repr__(self):
        """
        Returns the list of cities in the map as a string when the map object is called.
        Args:
            None
        Returns:
            self.cities(str): the list of cities in the map as a string
        Side Effects:
            None
        """
        return str(self.cities)
    
def bfs(Graph, Start, Goal):
    """
    Uses the Breadth First Search algorithm to find the shortest path between the starting city and end destination city.
    Args:
    Graph(Map): the map of cities and relationship between the cities
    Start(str): the starting city
    Goal(str): the end destination city
   
    Returns:
        Returns the shortest path between the starting city and end destination city as a list of cities. If there is no path to that end destination city, it returns None.

    Side Effects:
        None
    """
    explored = [] # a list to save the explored cities 
    queue = [[Start]]
    while queue != []:
        path = queue.pop(0)
        node = path[-1]

        if node not in explored:
            current_city_object = None
            for city in Graph.cities:
                if city.name == node:
                    current_city_object = city
                    break
            neighbors = current_city_object.neighbors
            for neighbor in neighbors.keys():
                new_path = list(path)
                new_path.append(str(neighbor))
                queue.append(new_path)

                if (str(neighbor)) == Goal:
                    return [str(city) for city in new_path]
            explored.append(node)
    print("Could not find a path")
    return None

def main(start, destination, connections):
    """
    This function uses the starting city, destination city, and connection between the cities to get the directions from the starting city to the end destination city. It uses information from the bfs function earlier to get the shortest path between both cities. 
    Args:
        start(str): the starting city
        destination(str): the end destination city
        connections(dictionary): a dictionary with the city key, and a list of tuples as the value. The tuples are neighboring city, distance, an interstate.
    Returns:
        A string with the directions to get from the starting city to the end destination city. If there is no path, it just returns None.
    """
    map = Map(connections)
    instructions = bfs(map, start, destination)
    if instructions is None:
        return None
    empty = ""
    try: # Used the try function to stop the program if there is any error.
        for i, city in enumerate(instructions): # Used enumerate to get the index of the city in the instructions list. This helps to check if the city is the starting city, a passing city, or destination city.
            if i == 0:
                message = (f"Starting at {city}")
                print(message)
                empty += message + "\n"
            if i< len(instructions) - 1:
                next_city = instructions[i + 1]
                current_city_object = None
                for city_object in map.cities:
                    if city_object.name == city:
                        current_city_object = city_object
                        break
                neighbors = {}
                for key, value in current_city_object.neighbors.items():
                    neighbors[str(key)] = value
                distance, interstate = neighbors[next_city]
                message = (f"Drive {distance} miles on {interstate} towards {next_city}, then")
                print(message)
                empty += message + "\n"
            if  i == len(instructions) - 1:
                message = "You will arrive at your destination"
                print(message)
                empty += message + "\n"
    except:
        sys.exit() # stops the program if there is any error in the code. 
    return empty




def parse_args(args_list):
    """Takes a list of strings from the command prompt and passes them through as arguments
    
    Args:
        args_list (list) : the list of strings from the command prompt
    Returns:
        args (ArgumentParser)
    """

    parser = argparse.ArgumentParser()
    
    parser.add_argument('--starting_city', type = str, help = 'The starting city in a route.')
    parser.add_argument('--destination_city', type = str, help = 'The destination city in a route.')
    
    args = parser.parse_args(args_list)
    
    return args

if __name__ == "__main__":
    
    connections = {  
        "Baltimore": [("Washington", 39, "95"), ("Philadelphia", 106, "95")],
        "Washington": [("Baltimore", 39, "95"), ("Fredericksburg", 53, "95"), ("Bedford", 137, "70"), ("Philadelphia", 139, "95")], 
        "Fredericksburg": [("Washington", 53, "95"), ("Richmond", 60, "95")],
        "Richmond": [("Charlottesville", 71, "64"), ("Williamsburg", 51, "64"), ("Durham", 151, "85"), ("Fredericksburg", 60, "95"), ("Raleigh", 171, "95")],
        "Durham": [("Richmond", 151, "85"), ("Raleigh", 29, "40"), ("Greensboro", 54, "40")],
        "Raleigh": [("Durham", 29, "40"), ("Wilmington", 129, "40"), ("Richmond", 171, "95")],
        "Greensboro": [("Charlotte", 92, "85"), ("Durham", 54, "40"), ("Ashville", 173, "40")],
        "Ashville": [("Greensboro", 173, "40"), ("Charlotte", 130, "40"), ("Knoxville", 116, "40"), ("Atlanta", 208, "85")],
        "Charlotte": [("Atlanta", 245, "85"), ("Ashville", 130, "40"), ("Greensboro", 92, "85")],
        "Jacksonville": [("Atlanta", 346, "75"), ("Tallahassee", 164, "10"), ("Daytona Beach", 86, "95")],
        "Daytona Beach": [("Orlando", 56, "4"), ("Miami", 95, "268"), ("Jacksonville", 86, "95")],
        "Orlando": [("Tampa", 94, "4"), ("Daytona Beach", 56, "4")],
        "Tampa": [("Miami", 281, "75"), ("Orlando", 94, "4"), ("Atlanta", 456, "75"), ("Tallahassee", 243, "98")],
        "Atlanta": [("Charlotte", 245, "85"), ("Ashville", 208, "85"), ("Chattanooga", 118, "75"), ("Macon", 83, "75"), ("Tampa", 456, "75"), ("Jacksonville", 346, "75"), ("Tallahassee", 273, "27") ],
        "Chattanooga": [("Atlanta", 118, "75"), ("Knoxville", 112, "75"), ("Nashville", 134, "24"), ("Birmingham", 148, "59")],
        "Knoxville": [("Chattanooga", 112,"75"), ("Lexington", 172, "75"), ("Nashville", 180, "40"), ("Ashville", 116, "40")],
        "Nashville": [("Knoxville", 180, "40"), ("Chattanooga", 134, "24"), ("Birmingam", 191, "65"), ("Memphis", 212, "40"), ("Louisville", 176, "65")],
        "Louisville": [("Nashville", 176, "65"), ("Cincinnati", 100, "71"), ("Indianapolis", 114, "65"), ("St. Louis", 260, "64"), ("Lexington", 78, "64") ],
        "Cincinnati": [("Louisville", 100, "71"), ("Indianapolis", 112, "74"), ("Columbus", 107, "71"), ("Lexington", 83, "75"), ("Detroit", 263, "75")],
        "Columbus": [("Cincinnati", 107, "71"), ("Indianapolis", 176, "70"), ("Cleveland", 143, "71"), ("Pittsburgh", 185, "70")],
        "Detroit": [("Cincinnati", 263, "75"), ("Chicago", 282, "94"), ("Mississauga", 218, "401")],
        "Cleveland":[("Chicago", 344, "90"), ("Columbus", 143, "71"), ("Youngstown", 75, "80"), ("Buffalo", 194, "90")],
        "Youngstown":[("Pittsburgh", 67, "76"), ("Cleveland", 75, "80")],
        "Indianapolis": [("Columbus", 176, "70"), ("Cincinnati", 112, "74"), ("St. Louis", 242, "70"), ("Chicago", 182, "65"), ("Louisville", 114, "65"), ("Mississauga", 498, "401")],
        "Pittsburgh": [("Columbus", 185, "70"), ("Youngstown", 67, "76"), ("Philadelphia", 305, "76"), ("New York", 389, "76"), ("Bedford", 107, "76")],
        "Bedford": [("Pittsburgh", 107, "76"), ("Washington", 137, "70")], 
        "Chicago": [("Indianapolis", 182, "65"), ("St. Louis", 297, "55"), ("Milwaukee", 92, "94"), ("Detroit", 282, "94"), ("Cleveland", 344, "90")],
        "New York": [("Philadelphia", 95, "95"), ("Albany", 156, "87"), ("Scranton", 121, "80"), ("Providence", 95, "181"), ("Pittsburgh", 389, "76")],
        "Scranton": [("Syracuse", 130, "81"), ("New York", 121, "80")],
        "Philadelphia": [("Washington", 139, "95"), ("Pittsburgh", 305, "76"), ("Baltimore", 106, "95"), ("New York", 95, "95")]
    }
    
    args = parse_args(sys.argv[1:])
    main(args.starting_city, args.destination_city, connections)