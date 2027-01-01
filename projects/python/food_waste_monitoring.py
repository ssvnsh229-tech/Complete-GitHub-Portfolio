print("Food Waste Monitoring")

days = ["Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday"]
prepared = []
served = []

for day in days:
    print("\n", day)
    p = int(input("Meals prepared: "))
    s = int(input("Meals served: "))

    prepared.append(p)
    served.append(s)

total_prepared = 0
total_served = 0

for i in range(len(days)):
    waste = prepared[i] - served[i]
    total_prepared += prepared[i]
    total_served += served[i]

    print(days[i], "Waste:", waste)

if total_prepared > 0:
    percentage = ((total_prepared - total_served)
                  / total_prepared) * 100
else:
    percentage = 0

print("\nTotal prepared:", total_prepared)
print("Total served:", total_served)
print("Waste percentage:", round(percentage, 2))

if percentage > 20:
    print("High food wastage")
else:
    print("Food wastage is within the limit")
