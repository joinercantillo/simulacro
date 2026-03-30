def show(clientlist):
    import csv
    import os
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_dir, 'data', 'clients.csv')
    try:
        with open(csv_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            listdat = list(reader)
            if listdat:
                print("\n=== CLIENTS ===")
                for row in listdat:
                    print(f"Client Id: {row['Client Id']}, Name: {row['Name']}, Age: {row['Age']}, Type of plan: {row['Type of plan']}, State: {row['State']}")
            else:
                print("The client list is empty.")
            return listdat
    except FileNotFoundError:
        print(f"File not found: {csv_path}")
        return []