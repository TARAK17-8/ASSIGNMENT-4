try:
    text=input("Enter text to write to the file: ")
    file=open("output.txt","w")
    file.write(text+"\n")
    file.close()
    print("Data successfully written to output.txt.\n")
    more_text=input("Enter additional text to append: ")
    file=open("output.txt","a")
    file.write(more_text+"\n")
    file.close()
    print("Data successfully appended.\n")
    print("Final content of output.txt:")
    file=open("output.txt","r")
    for line in file:
        print(f"{line.strip()}")
    file.close()
except:
    print("Error occurred while handling the file.")