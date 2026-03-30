def delc(clientlist):
    import csv
    import os
    print("\n=== DELETE A CLIENT ===")
    id = input("Enter the client ID to delete: ")
    found = False
    for p in clientlist:
        if p['Client Id'].lower() == id.lower():
            clientlist.remove(p)
            print(f"client '{id}' has been deleted.")
            found = True
            break
    
    if not found:
        print(f"Client '{id}' not found in inventory.")
    else:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        csv_path = os.path.join(base_dir, 'data', 'clients.csv')
        try:
            with open(csv_path, 'w', newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["Client Id", "Name", "Age", "Type of plan", "State"])
                writer.writeheader()
                writer.writerows(clientlist)
        except FileNotFoundError as e:
            print(f"Error saving: {e}")
    
    return clientlist