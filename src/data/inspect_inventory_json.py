import json 
from pathlib import Path
inventory_path= Path("data/processed/hcp/inventory.json")
with inventory_path.open("r",encoding="utf-8") as file : 
    inventory=json.load(file)
print ("Type:",type(inventory).__name__)

if isinstance(inventory,dict):
    print("Keys:",list(inventory.keys()))

elif isinstance(inventory,list): 
    print ("Number of elements : ",len(inventory))
    print ("First element :",inventory[0] if inventory else "Empty list")
print ("\n Source:", inventory.get("source"))
print ("Number of file :",inventory.get("number_of_files"))
files =inventory.get("files",[])
print ("Type of files :",type(files).__name__)
print("Actual number of files :",len(files))
if isinstance(files,list) and files :
    for file_info in files :  
     print ("\nFile :",file_info["file_name"])
     sheets_info = file_info["sheets_info"]
     for sheet in sheets_info : 
         print ("Sheet:",sheet["sheet_name"],"\nRows:",sheet["rows"],"\nColumns:",sheet["columns"])

