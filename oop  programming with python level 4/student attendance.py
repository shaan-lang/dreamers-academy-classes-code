class student:
    def __init__(self,name,roll):

        self.name = name
        self.roll = roll
        self.total_classes=0
        self.present_classes=0

    def mark_present(self):
        self.total_classes=self.total_classes+1
        self.present_classes=self.present_classes+1

    def mark_absent(self):
        self.total_classes=self.total_classes+1

    def get_percentage(self):
        if self.total_classes==0:
            return 0
        
        return (self.present_classes/self.total_classes)*100
        
class Attendance_manager:
    def __init__(self):
        self.students = []

    def add_student(self,student):
        self.students.append(student)

    def mark_attendance(self, roll, status):
        for student in self.students:
            if student.roll == roll:
                if status == "present":
                    student.mark_present()
                else:
                    student.mark_absent()

    def show_report(self):
        print("\nAttendance Report\n")

        for student in self.students:
            print(f"Name: {student.name}")
            print(f"Roll: {student.roll}")
            print(f"Total Classes: {student.total_classes}")
            print(f"Present: {student.present_classes}")
            print(f"Attendance: {student.attendance_percentage():.2f}%")
            print("-" * 30)

manager = Attendance_manager()

while True:
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    student = student(name, roll)
    manager.add_student(student)

    choice = input("Do you want to add another student? (yes/no): ").lower().strip()
    if choice != "yes":
        break

roll =(input("Enter student roll number:"))
status = input("Present/Absent:").lower().strip()

manager.mark_attendance(roll, status)

    
