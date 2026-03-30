def add(clientlist):
    import csv
    import os
    validation = int(input("Do you want to add clients? (yes=1/no=0): "))
    while validation == 1:
        try:
            id = input("Client ID: ")
            name = str(input("Name: "))
            age = int(input("Age: "))
            typeplan = input("Type of plan (1- MONTLY/ 2- TRIMESTRAL/ 3- ANUAL): ")
            if typeplan == '1':
                typeplan = "MONTLY"
            elif typeplan == '2':
                typeplan = "TRIMESTRAL"
            elif typeplan == '3':
                typeplan = "ANUAL"
            elif typeplan not in ['1', '2', '3']:
                print("Invalid input. Defaulting to 'MONTLY'.")
                typeplan = "MONTLY"
            else:
                print("Invalid plan type. Defaulting to 'MONTLY'.")
                typeplan = "MONTLY"
            state = input("State:1=active, 0=inactive: ")
            if state == '1':
                state = "active"
            elif state == '0':
                state = "inactive"
            elif state not in ['1', '0']:   
                print("Invalid input. Defaulting to 'inactive'.")
                state = "inactive"
            
            clientlist.append({'Client Id': id, 'Name': name, 'Age': age, 'Type of plan': typeplan, 'State': state})
            
            # Get the correct CSV file path
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            csv_path = os.path.join(base_dir, 'data', 'clients.csv')
            
            with open(csv_path, 'w', newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["Client Id", "Name", "Age", "Type of plan", "State"])
                writer.writeheader()
                writer.writerows(clientlist)
            
            print(f"Client '{name}' added successfully.")
            validation = int(input("Add another client? (yes=1/no=0): "))
            if validation == 0:
                print("Returning to main menu...")
        except FileNotFoundError as e:
            print(f"Error: CSV file path not found. {e}")
            break
        except ValueError:
            print("Error: Enter valid values (cost must be a number, quantity must be an integer)")
    return clientlist