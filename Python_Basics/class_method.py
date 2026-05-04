'''class Student:
    institute="OneTeam"
    def __init__(self,n,c):
        self.name=n
        self.course=c

    @classmethod
    def ChangeInstitute(cls):
        cls.institute="ABC"

    def display(self):
        print(self.institute,self.name,self.course)

std=Student("Ebin","python")

std.display()
std.ChangeInstitute()
print(std.institute)
print(Student.institute)
'''

class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, date_string):
        day, month, year = map(int, date_string.split('-'))
        return cls(year, month, day)

date = Date.from_string('16-07-2023') # Date(2023,07,16)
print(date.year, date.month, date.day)