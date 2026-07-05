
class Programmer ():

    def __init__ (self, name, job_title):
        self.name = name
        self.job_title = job_title
        self.working = 0
        if job_title == 'Junior':
            self.salry = 10
        if job_title == 'Middle':
            self.salry = 15
        if job_title == 'Senior':
            self.salry = 20
        if job_title != 'Junior'  :
            print(f" Объект не праильно инициализирован,\n должности {job_title} не существует ")
    
    def work (self, time):
        self.working += time
    
    def rise (self):
        if self.job_title == 'Junior':
            self.title = 'Middle'
        if self.job_title == 'Middle':
            self.title = 'Senior'
        if self.job_title == 'Senior':
            self.salary += 1

r = Programmer('fsdfsd','Junior')
r.rise()
print(f'{r.job_title}')






























# class Point():

#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def move(self, lengthx, lengthy):
#         self.x+=lengthx
#         self.y+=lengthy 

#     def length(self, p):
#         return round(((self.x - p.x)**2 + (self.y - p.y)**2) ** 0.5, 2) 



























# class Penis():
#     """Описание пениса"""
#     def __init__(self, color, length):
#         self.color = color
#         self.length = length
#         self.points = 0
    
#     def sex(self):
#         """Трахает сучек"""
#         print("Сучка удволетворена")

# Pns_Denisa = Penis("White", 16)

# print(Pns_Denisa.color)
