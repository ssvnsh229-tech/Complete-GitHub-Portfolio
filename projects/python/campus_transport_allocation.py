print("Campus Transport Allocation")

routes = ["Route A", "Route B", "Route C"]
passengers = []
capacity = []
buses = []

for route in routes:
    print("\n", route)
    p = int(input("Number of passengers: "))
    c = int(input("Capacity of one bus: "))

    passengers.append(p)
    capacity.append(c)

    if p < 0 or c <= 0:
        buses.append(-1)
    else:
        count = p // c
        if p % c != 0:
            count += 1
        buses.append(count)

for i in range(len(routes)):
    print("\nRoute:", routes[i])

    if buses[i] == -1:
        print("Invalid passenger count or capacity")
    else:
        print("Passengers:", passengers[i])
        print("Buses required:", buses[i])
        print("Total seats:", buses[i] * capacity[i])
        print("Unused seats:",
              buses[i] * capacity[i] - passengers[i])

print("\nTransport allocation completed.")
