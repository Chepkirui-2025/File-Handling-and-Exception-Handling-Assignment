file_name=input("Enter the file name to read:")
try:
    with open(file_name,"r",encoding="utf-8") as f:
        content = f.read()
        modified = content.upper()
        new_file = f"modified_{file_name}"
        with open(new_file,"w", encoding="utf-8") as f:
            f.write(modified)
            print(f"✅ File has been modified and saved as:{new_file}")
except FileNotFoundError:
    print("❌ Error: That file was not found. Please check the name and try again.")
except PermissionError:
    print("❌ Error: You don't have permission to read this file.")
except Exception as e:
    print(f"❌ An unexpected error occured: {e}")
            






