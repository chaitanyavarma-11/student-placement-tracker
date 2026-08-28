class StudentProfile:
    # Class Variables
    platform = "KodNest"
    total_students = 0

    def __init__(self, student_id, name, branch, score):
        self.student_id = student_id
        self.name = name
        self.branch = branch
        self.__score = 0  # Initialize private attribute
        self.score = score  # Use property setter for validation
        # Increment total students count when object is successfully created
        StudentProfile.total_students += 1

    # Score Property Get and Set
    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, new_score):
        if StudentProfile.is_valid_score(new_score):
            self.__score = int(new_score)
        else:
            print("Invalid score. Score must be between 0 and 100.")

    # Static Method: Validate Score
    @staticmethod
    def is_valid_score(score):
        return 0 <= int(score) <= 100

    # Static Method: Normalize Name
    @staticmethod
    def normalize_name(name):
        return name.strip().title()

    # Instance Method: Placement Status
    def get_placement_status(self):
        if 80 <= self.__score <= 100:
            return "Placement Ready"
        elif 60 <= self.__score <= 79:
            return "Needs More Practice"
        else:
            return "Not Ready"

    # Instance Method: Display Profile
    def display_profile(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Branch: {self.branch}")
        print(f"Mock Score: {self.__score}")
        print(f"Placement Status: {self.get_placement_status()}")
        print(f"Platform: {StudentProfile.platform}\n")

    # Alternative Constructor
    @classmethod
    def from_string(cls, student_data):
        parts = student_data.split(",")
        student_id = parts[0].strip()
        name = cls.normalize_name(parts[1])
        branch = parts[2].strip()
        score = int(parts[3].strip())
        return cls(student_id, name, branch, score)

    # Class Method: Change Platform
    @classmethod
    def change_platform(cls, new_platform):
        cls.platform = new_platform

    # Class Method: Display Total Students
    @classmethod
    def show_total_students(cls):
        print(f"Total Students: {cls.total_students}\n")


def main():
    students = []

    while True:
        print("===== Student Placement Tracker =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Update Student Score")
        print("4. Change Platform")
        print("5. Show Total Students")
        print("6. Exit")
        
        choice = input("Enter your choice: ").strip()
        print()

        if choice == "1":
            student_data = input("Enter student details (StudentID,Name,Branch,Score): ")
            try:
                # Extract ID first to check for duplicates before incrementing count
                parts = student_data.split(",")
                entered_id = parts[0].strip()

                # Check if ID already exists
                if any(s.student_id == entered_id for s in students):
                    print("Student ID already exists.\n")
                else:
                    # Temporarily decrement counter offset if invalid score rejects creation, 
                    # or handle via clean creation check. Here we validate score first:
                    raw_score = int(parts[3].strip())
                    if not StudentProfile.is_valid_score(raw_score):
                        print("Invalid score. Score must be between 0 and 100.\n")
                        continue

                    new_student = StudentProfile.from_string(student_data)
                    students.append(new_student)
                    print("Student added successfully.\n")
            except (IndexError, ValueError):
                print("Invalid format or data entered. Please try again.\n")

        elif choice == "2":
            if students:
                for student in students:
                    student.display_profile()
            else:
                print("No students found.\n")

        elif choice == "3":
            search_id = input("Enter Student ID: ").strip()
            found = False
            for student in students:
                if student.student_id == search_id:
                    found = True
                    try:
                        new_score = int(input("Enter New Score: "))
                        old_score = student.score
                        student.score = new_score
                        
                        # Only report success if score actually changed or was validly set
                        if student.score == new_score or (new_score == student.score):
                            print("Score updated successfully.")
                            print(f"Updated Score: {student.score}")
                            print(f"Updated Status: {student.get_placement_status()}\n")
                    except ValueError:
                        print("Invalid score format entered.\n")
                    break
            if not found:
                print("Student not found.\n")

        elif choice == "4":
            new_platform = input("Enter the new platform name: ").strip()
            StudentProfile.change_platform(new_platform)
            print("Platform changed successfully.\n")

        elif choice == "5":
            StudentProfile.show_total_students()

        elif choice == "6":
            print("Thank you for using the Student Placement Tracker.")
            break

        else:
            print("Invalid choice. Please select an option from 1 to 6.\n")


if __name__ == "__main__":
    main()