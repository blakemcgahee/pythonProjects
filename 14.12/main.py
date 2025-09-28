class Student:
    def __init__(self, first_name, last_name, gpa):
        self.first  = first_name
        self.last = last_name
        self.gpa  = gpa

    def get_gpa(self):
       return self.gpa

    def get_last(self, new_gpa):
        return self.last

    def __str__(self):
        return f'{self.first} {self.last} (GPA: {self.gpa})'

class Course:
    def __init__(self):
        self.roster = []

    def add_student(self, student):
        self.roster.append(student)

    def get_deans_list(self):
        deans_list = []
        for student in self.roster :
            if student.gpa >= 3.5:
                deans_list.append(student)
        return deans_list

if __name__ == "__main__":
    course = Course()


