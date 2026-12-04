class students:


    def __init__(self):

        self.name="  "
        self.marks=0
    def get_name(self):
        return self.name
    def set_name(self,name):
        self.name=name
    def set_marks(self,marks):
         self.marks=marks
    def get_marks(self):
        return self.marks
s=students()
s.set_name("rrrr")
s.set_marks(90)
print(s.get_name())
print(s.get_marks())
