def updatec(clientlist):
    import csv
    import os
    print("\n=== UPDATE CLIENT ===")
    id = input("Enter the client id to update: ")
    found = False
    
    for client in clientlist:
        if client['Client Id'].lower() == id.lower():
            newid = input("Enter the new client ID (press Enter to keep current): ") 
            new_name = input("Enter the new client name (press Enter to keep current): ")
            new_age = input("Enter the new client age (press Enter to keep current): ")
            new_type = input("Enter the new type of plan (1=MONTLY, 2=TRIMESTRAL, 3=ANUAL) (press Enter to keep current): ")
            if new_type == "1":
                new_type = "MONTLY"
            elif new_type == "2":
                new_type = "TRIMESTRAL"
            elif new_type == "3":
                new_type = "ANUAL"
            new_state = input("Enter the new state (1=active, 0=inactive, press Enter to keep current): ")
            if new_state == "1":
                new_state = "active"    
            elif new_state == "0":
                new_state = "inactive"
            try:
                if newid:
                    client['Client Id'] = newid
                if new_name:
                    client['Name'] = new_name
                if new_age:
                    client['Age'] = new_age
                if new_type:
                    client['Type of plan'] = new_type
                if new_state:
                    client['State'] = new_state

                print("\nClient updated successfully.")
                found = True
            except ValueError:
                print("Error: Cost must be a number, quantity must be an integer.")
                return clientlist
            break
    
    if not found:
        print(f"Client '{id}' not found.")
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