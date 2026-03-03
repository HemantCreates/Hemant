import heapq

graph = {

"Entrance": {"Registration":5},

"Registration": {"Entrance":5, "Main Hall":5, "LIFT_1":8},

"Main Hall": {"Registration":5, "Pediatrics":6, "General Medicine":5},

"Pediatrics": {"Main Hall":6, "Urology":12, "Radiodiagnosis":14},

"Urology": {"Pediatrics":12, "Radiodiagnosis":9},

"Radiodiagnosis": {"Urology":9, "Pathology":7},

"Pathology": {"Radiodiagnosis":7, "Pulmonary Medicine":11},

"Pulmonary Medicine": {"Pathology":11, "Blood Bank":9},

"General Medicine": {"Main Hall":5, "Ophthalmology":8},

"Ophthalmology": {"General Medicine":8, "Endocrinology":7, "OBG":10},

"Endocrinology": {"Ophthalmology":7, "Cardiology":6},

"Cardiology": {"Endocrinology":6, "ENT":9, "Anesthesia":5},

"Anesthesia": {"Cardiology":5},

"OBG": {"Ophthalmology":10, "Emergency":6},

"Emergency": {"OBG":6, "Blood Bank":5},

"ENT": {"Cardiology":9, "Blood Bank":6},

"Blood Bank": {"Emergency":5, "ENT":6, "Dermatology":8, "General Surgery":9, "Stairs_1":7},

"Dermatology": {"Blood Bank":8, "Orthopaedics":10},

"Orthopaedics": {"Dermatology":10, "General Surgery":7},

"General Surgery": {"Blood Bank":9, "Orthopaedics":7},

"LIFT_1": {"Registration":8, "LIFT_2":6},

"LIFT_2": {"LIFT_1":6, "Pediatric Surgery":9, "Anatomy":7},

"Pediatric Surgery": {"LIFT_2":9, "Community Medicine":8},

"Community Medicine": {"Pediatric Surgery":8, "Biochemistry":7},

"Biochemistry": {"Community Medicine":7, "Stairs_2":6},

"Stairs_1": {"Blood Bank":7, "Stairs_2":6},

"Stairs_2": {"Stairs_1":6, "Biochemistry":6, "Dentistry":7, "Nephrology":8, "Plastic Surgery":9},

"Dentistry": {"Stairs_2":7, "Psychiatry":6},

"Psychiatry": {"Dentistry":6, "Neurology":7},

"Neurology": {"Psychiatry":7, "Pharmacology":6},

"Pharmacology": {"Neurology":6, "Neuro Surgery":9},

"Neuro Surgery": {"Pharmacology":9, "Nephrology":7},

"Nephrology": {"Stairs_2":8, "Neuro Surgery":7},

"Plastic Surgery": {"Stairs_2":9, "Thoracic Surgery":8},

"Thoracic Surgery": {"Plastic Surgery":8, "Physiology":7},

"Physiology": {"Thoracic Surgery":7, "Anatomy":6},

"Anatomy": {"Physiology":6, "Microbiology":8, "LIFT_2":7},

"Microbiology": {"Anatomy":8, "Forensic Medicine":7},

"Forensic Medicine": {"Microbiology":7, "Radiotherapy":6},

"Radiotherapy": {"Forensic Medicine":6}

}

def dijkstra(graph, start, goal):

    queue = [(0, start)]
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {}

    while queue:

        current_distance, current_node = heapq.heappop(queue)

        if current_node == goal:
            break

        for neighbor, weight in graph[current_node].items():

            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(queue, (distance, neighbor))

    path = []
    node = goal

    while node != start:
        path.append(node)
        node = previous.get(node)

        if node is None:
            return None, None

    path.append(start)
    path.reverse()

    return path, distances[goal]

print("\nAvailable Departments:\n")

for node in graph:
    print(node)

start = input("\nEnter Start Department: ")
goal = input("Enter Destination Department: ")

path, distance = dijkstra(graph, start, goal)

if path:
    print("\nShortest Route:")
    print(" → ".join(path))
    print("Total Distance:", distance)

else:
    print("No route found")
