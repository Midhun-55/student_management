class Student:

    def __init__(self, sid, name, age, dept):

        if not sid.strip() or not name.strip() or not dept.strip():
            raise ValueError("ID, name and department are required")

        if not isinstance(age, int) or not 1 <= age <= 120:
            raise ValueError("Age must be an integer from 1 to 120")

        self.sid = sid
        self.name = name
        self.age = age
        self.dept = dept

    def display(self):
        print(self.sid, self.name, self.age, self.dept)

    def to_record(self):
        return {
            "sid": self.sid,
            "name": self.name,
            "age": self.age,
            "dept": self.dept
        }