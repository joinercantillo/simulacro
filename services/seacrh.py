def search(clientlist):
    import os
    import csv
    print("\n=== SEARCH CLIENT ===")
    name = input("Enter the client name to search: ")
    found_clients = [c for c in clientlist if c['Name'].lower() == name.lower()]
    
    if found_clients:
        print("\nClient(s) found:")
        for client in found_clients:
            print(f"  Client Id: {client['Client Id']}, Name: {client['Name']}, Age: {client['Age']}, Type of plan: {client['Type of plan']}, State: {client['State']}")
    else:
        print(f"No clients found with the name '{name}'.")
    
    return clientlist