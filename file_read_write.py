def modify_file(input_file, output_file):
 try:
     with open(input_file, 'r') as infile: content = infile .read()
     modified_content = content .upper()
     with open(output_file,'w') as outfile: outfile.write(modified_content)
     print(f"✔ File modified successfully! Output saved as {output_file}")
 except FileNotFoundError:
     print(f"❌ Error: File'{input_file}' not found!")
 except IOError:
     print(f"❌ Error: could not read/write files!")
 if __name__ == "__main__" :
      input_file = input("Enter input filename: ")
      output_file = input("Enter output filename: ")
      modify_file(input_file, output_file)