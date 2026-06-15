class Dragon_School:
    def __init__(self,principal,teacher,student):
        self.principal=principal
        self.teacher=teacher
        self.student=student
    def display(self):
        print(self.principal)
        print(self.teacher)
        print(self.student)
        #print ("Hi!")
kameschool=Dragon_School("Goku","Vegeta","Gohan")
kameschool.display()
canon=Dragon_School("Trunks","Bulma","Chichi")
canon.display()