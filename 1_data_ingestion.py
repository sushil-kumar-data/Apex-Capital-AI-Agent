# IMPORT SECTION: We are bringing in tools from the outside world.
# os is a built-in Python tool that lets us talk to your Windows Operating System (like finding file paths).
import os

# DEFINING A FUNCTION: This is a reusable block of code. Think of it like a SQL Stored Procedure.
def ingest_text_file(file_path):
    print(f"Starting ingestion for: {file_path}")
    
    # ERROR HANDLING: This is the 'try/except' block. 
    # If the file is missing, the code won't just crash and burn; it will catch the error politely.
    try:
        # 'with open' tells Python to open the file, read it, and AUTOMATICALLY close it when done.
        # 'r' stands for Read Mode. 'utf-8' handles special characters.
        with open(file_path, 'r', encoding='utf-8') as file:
            # We read the entire document and save it into a variable called 'raw_text'
            raw_text = file.read()
            
        print("Success! Data loaded into memory.")
        print("-" * 30)
        print(raw_text) # This prints the data to the terminal so we can see it.
        
        return raw_text # This hands the data back so the rest of the program can use it later.
        
    except FileNotFoundError:
        print("Error: The file was not found. Please check the path.")

# EXECUTION SECTION: This is where we actually push the start button.
if __name__ == "__main__":
    # We define exactly where the file lives relative to this Python script
    target_file = "data/apex_capital_report.txt"
    
    # We call our function and pass the file path into it
    document_data = ingest_text_file(target_file)