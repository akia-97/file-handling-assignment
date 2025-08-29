def read_file_saftey():
    filename = input("Enter the filename to read: ")
    try:
         with open(filename, 'r') as file:
           content = file.read()
           print("\n File content:")  
           print("-" * 30)
           print(content)
           print("-" * 30) 
     
    except     FileNotFoundError:
     print(f"❌ Error: The file '{filename}' does not exist!")
    except PermissionError:
     print(f"❌ Error: Permission denied to read '{filename}'!")
    except Exception as e:
     print(f"❌ Unexpected error: {e}")
    if __name__ == "__main__":
         read_file_saftey
    