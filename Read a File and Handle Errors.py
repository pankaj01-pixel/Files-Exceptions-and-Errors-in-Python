
with open('sample.txt', 'w') as file:
    file.write("Reading file content\n")
    file.write("Line 1: This is a sample text file.      \n")
    file.write("Line 2: It contains multiple lines.    \n")


try:
    with open('sample.txt', 'r') as file:
        print("File contents:")
        for line in file:
            print(line, end='')  
except FileNotFoundError:
    print("Error: 'sample.txt' does not exist.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")