students={}
while True:
 print("\n1. Add student\n2. Update student grade\n3. Print all grades\n4. Exit")
 choice=input("Enter your choice: ").strip()
 if choice=="1":
  name=input("Enter student name: ").strip(); grade=input("Enter grade: ").strip(); students[name]=grade; print("Student added successfully.")
 elif choice=="2":
  name=input("Enter student name to update: ").strip()
  if name in students: students[name]=input("Enter new grade: ").strip(); print("Grade updated successfully.")
  else: print("Student not found.")
 elif choice=="3":
  if students:
   for name,grade in students.items(): print(f"{name}: {grade}")
  else: print("No students found.")
 elif choice=="4": break
 else: print("Invalid choice.")
