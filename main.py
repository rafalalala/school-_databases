from sqlmodel import SQLModel, Field, create_engine, Session

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
engine  = create_engine(sqlite_url, echo=True)

class Classschool (SQLModel, table = True):
  id:int|None = Field(default=None, primary_key=True)
  name:str
# ---------

class Subject (SQLModel, table = True):
  id:int|None = Field(default=None, primary_key=True)
  name:str
# ---------

class Student (SQLModel, table = True):
  id:int|None = Field(default=None, primary_key=True)
  name:str
  age:int| None = None
  phone_number:str 
  Classschool_id:int = Field(foreign_key="classschool.id")



# ---------
class Teacher (SQLModel, table = True):
  id:int|None = Field(default=None, primary_key=True)
  name:str
  salary:int
  Subject_id:int = Field(foreign_key="subject.id")
# ---------

class Grad (SQLModel, table = True):
  id:int|None = Field(default=None, primary_key=True)
  grad:int
  Subject_id:int = Field(foreign_key="subject.id")
  Student_id:int = Field(foreign_key="student.id")


# ---------
class Classteacher (SQLModel, table = True):
  id:int|None = Field(default=None, primary_key=True)
  Classschool_id:int = Field(foreign_key="classschool.id")
  Teacher_id:int = Field(foreign_key="teacher.id")

# ---------
def addclassschool():
 class1 = Classschool(name = "1st primary")
 class2 = Classschool(name = "2nd primary")
 class3 = Classschool(name = "3rd primary")
 class4 = Classschool(name = "4th primary")
 class5 = Classschool(name = "5th primary")
 class6 = Classschool(name = "6th primary")

 with Session(engine) as session:
   session.add(class1)
   session.add(class2)
   session.add(class3)
   session.add(class4)
   session.add(class5)
   session.add(class6)
   session.commit()

# ----------

def addsubject():
 Subject1 = Subject(name = "Math")
 Subject2 = Subject(name = "Science")
 Subject3 = Subject(name = "English")
 Subject4 = Subject(name = "History")
 Subject5 = Subject(name = "Geography")
 Subject6 = Subject(name = "Computer")

 with Session(engine) as session:
   session.add(Subject1)
   session.add(Subject2)
   session.add(Subject3)
   session.add(Subject4)
   session.add(Subject5)
   session.add(Subject6)
   session.commit()
# ---------
def addStudent():
 Student1 = Student(name = "Mohammad", age = 8, phone_number = "07865432987", Classschool_id = 3  )
 Student2 = Student(name = "Rafal", age = 9, phone_number = "07869942987",Classschool_id = 2 )
 Student3 = Student(name = "Tabark", age = 7, phone_number = "0785552987", Classschool_id = 1)
 Student4 = Student(name = "zoy", age = 10, phone_number="07865438888", Classschool_id = 4 )
 Student5 = Student(name = "Ansam", age =11, phone_number="07865004387", Classschool_id = 5 )
 Student6 = Student(name = "Aesar", age = 12, phone_number= "07887899654",Classschool_id = 6 )

 with Session(engine) as session:
   session.add(Student1)
   session.add(Student2)
   session.add(Student3)
   session.add(Student4)
   session.add(Student5)
   session.add(Student6)
   session.commit()

# --------------
def addteacher():
 Teacher1 = Teacher(name = "Ali", salary = 900.000, Subject_id = 3 )
 Teacher2 = Teacher(name = "Samira", salary = 800.000, Subject_id = 6)
 Teacher3 = Teacher(name = "Aseel", salary = 600.000, Subject_id = 4)
 Teacher4 = Teacher(name = "Amna", salary = 750.000, Subject_id = 1)
 Teacher5 = Teacher(name = "Sara", salary =890.000, Subject_id = 2)
 Teacher6 = Teacher(name = "Ahmed", salary = 500.000, Subject_id = 5)

 with Session(engine) as session:
   session.add(Teacher1)
   session.add(Teacher2)
   session.add(Teacher3)
   session.add(Teacher4)
   session.add(Teacher5)
   session.add(Teacher6)
   session.commit()
# -------------


def addGrad():
 Grad1 =Grad(grad = 66, Student_id= 5 , Subject_id = 3 )
 Grad2 = Grad(grad = 88, Student_id= 1 , Subject_id = 6)
 Grad3 = Grad(grad = 90, Student_id= 2, Subject_id = 4)
 Grad4 = Grad(grad = 40, Student_id= 3 , Subject_id = 1)
 Grad5 = Grad(grad = 80, Student_id= 4 , Subject_id = 2)
 Grad6 = Grad(grad = 100, Student_id= 6, Subject_id = 5)

 with Session(engine) as session:
   session.add(Grad1)
   session.add(Grad2)
   session.add(Grad3)
   session.add(Grad4)
   session.add(Grad5)
   session.add(Grad6)
   session.commit()

# ------------
def addClassteacher():
 Classteacher1 =Classteacher(Classschool_id = 1, Teacher_id= 5 )
 Classteacher2 = Classteacher(Classschool_id = 3, Teacher_id= 1)
 Classteacher3 = Classteacher(Classschool_id = 2, Teacher_id= 2)
 Classteacher4 = Classteacher(Classschool_id = 4, Teacher_id= 3)
 Classteacher5 = Classteacher(Classschool_id = 6, Teacher_id= 4)
 Classteacher6 = Classteacher(Classschool_id = 5, Teacher_id= 6,)

 with Session(engine) as session:
   session.add(Classteacher1)
   session.add(Classteacher2)
   session.add(Classteacher3)
   session.add(Classteacher4)
   session.add(Classteacher5)
   session.add(Classteacher6)
   session.commit()












def create_db():
  SQLModel.metadata.create_all(engine)




def main():
   create_db()
   addclassschool()
   addsubject()
   addStudent()
   addteacher()
   addGrad()
   addClassteacher()
if __name__ == "__main__":
    main()
