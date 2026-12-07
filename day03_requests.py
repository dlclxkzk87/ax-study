import csv

statuses = ["pending", "approved"]

with open("requests.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "status"])
    writer.writeheader()
    writer.writerows(
        {"id": i, "status": statuses[i % 2]}
        for i in range(1, 11)
    )