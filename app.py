import csv
import os
from services import addclient
from services.addclient import add
from services.show import show
from services.statistics import calculateStatistics
from services.delc import delc
from services.seacrh import search
from services.update import updatec

clientlist = []
menu = ["1 - Add Client", 
        "2 - list clients",
        "3 - Delete client", 
        "4 - Search client",
        "5 - Update client", 
        "6 - EXIT"]

option = 0

while option != 6: 
    print("\n--- MAIN MENU ---")
    for item in menu:
        print(item)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, 'data', 'clients.csv')
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        inventory = list(reader)
    
    try:
        option = int(input("Select an option (1-7): "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if option == 1:
        add(inventory)
    elif option == 2:
        show(inventory)
    elif option == 3:
        delc(inventory)
    elif option == 4:
        search(inventory)
    elif option == 5:
        updatec(inventory)
    elif option == 6:
        print("\nGOODBYE!")
        break
    else:
        print("Invalid option. Please select between 1-7.")