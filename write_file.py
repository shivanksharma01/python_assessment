content=input("Enter content to write to the file: ")
with open("student_notes.txt","w") as file: file.write(content)
print("Content written to student_notes.txt")
