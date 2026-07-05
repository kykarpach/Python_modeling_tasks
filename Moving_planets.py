import numpy as np
import matplotlib.pyplot as plt


class Sun ():
    def __init__(self, M, x, y):
        self.M = M
        self.x = x 
        self.y = y

class Planet ():

    def __init__(self, m, x, y, v_x, v_y):

        self.m = m
        self.x = x 
        self.y = y 
        self.v_x = v_x
        self.v_y = v_y

        self.r = np.array([self.x, self.y])
        self.V = np.array([self.v_x, self.v_y])
        self.X = np.array([])
        self.Y = np.array([])
        self.VX = np.array([])
        self.VY = np.array([])

        self.array_time = np.array([]) # Массив куда мы записываем каждый последующий момент времени
        self.tau = 0 # Время в течение которго мы считаем секториальную скорость
        self.t = 0 # Это изменяемое время, которое отсчитывается от нуля + 1 шаг
        self.t_0 = 0 # Это неизменное время равное dt  всегда 

        self.array_area = np.array([]) # Этот массив будет хранить в себе площадь в каждый момет времени

        self.n = 0
        self.const_x = 0
        self.const_x = 0

        self.U = 0
        self.E_k = 0

        self.array_max_min = np.array([])
        self.result_funcshion_semi_major_axis = np.array([])

        self.L = np.cross(self.r , self.V * self.m)
        # self.a = -(6.67 * (10 ** -11) * 2*(10 ** 30)) * self.r / ((np.linalg.norm(self.r) ) ** 3)

    def f1(self, Sun, dt):
        self.a = -(6.67 * (10 ** -11) * Sun.M) * self.r / ((np.linalg.norm(self.r) ) ** 3)

        self.t_0 = dt # const ! НЕ ТРОГАТЬ
        self.t = dt
        self.i = 0
        while self.i < 10000 :
            
            self.i += 1

            self.X = np.append(self.X, self.r[0])
            self.Y = np.append(self.Y, self.r[1])
            self.VX = np.append(self.VX, self.V[0])
            self.VY = np.append(self.VY, self.V[1])
            self.array_time = np.append(self.array_time, self.t)
            self.t += dt
            
            self.V = self.V + 0.5 * self.a * dt
            self.r = self.r + 0.5 * self.V * dt 
            self.a = -(6.67 * (10 ** -11) * Sun.M) * self.r / np.linalg.norm(self.r) ** 3 
        
        self.result = np.array([self.X, self.Y]) 

        return self.result

    def array_coordinate(self, Sun, dt):

        self.a = -(6.67 * (10 ** -11) * Sun.M) * self.r / ((np.linalg.norm(self.r) ) ** 3)

        self.t_0 = dt # const ! НЕ ТРОГАТЬ
        self.t = dt
        self.i = 0
        while self.i < 10000 :
            
            self.i += 1

            self.X = np.append(self.X, self.r[0])
            self.Y = np.append(self.Y, self.r[1])
            self.VX = np.append(self.VX, self.V[0])
            self.VY = np.append(self.VY, self.V[1])
            self.array_time = np.append(self.array_time, self.t)
            self.t += dt
            
            self.V = self.V + self.a * self.t_0
            self.r = self.r + self.V * self.t_0
            self.a = -(6.67 * (10 ** -11) * Sun.M) * self.r / np.linalg.norm(self.r) ** 3        
        
        self.result = np.array([self.X, self.Y]) 

        return self.result
    
    def area(self, T_0, Tau ):
        
        self.Area = 0  # Переменная хранит площадь которая в каждый момент времени одинаковая
        self.T0 = 0 # Время которое примерно равно T_0 , с него начинается отсчет площади

        self.i = 0
        while self.i < self.array_time.size : 
            
            self.i += 1

            if self.array_time[self.i] >= T_0 :
                
                self.T0 = self.array_time[self.i]

                break # тут у меня есть итератор с которого я должен начать считать площадь
        
        self.new_area_time = np.array([]) # Этот массив хранит время в течение которого мы считаем площадь

        self.r_help = np.array([self.X[self.i], self.Y[self.i]])    # Так как поле центральное S' = const
        self.v_help = np.array([self.VX[self.i], self.VY[self.i]])  # А значит можем посчитать один раз время за dt которое
        self.Area += 0.5 * ( np.linalg.norm(np.cross(self.r_help , self.V)) ) * self.t_0 # как раз равно self.t
        
        # print (f' self.T0 = {self.T0} \n Tau = {Tau}')

        self.time_0 = 0
        while self.time_0 < Tau : # Есть смысл сделать этот цикл do while

            self.new_area_time = np.append(self.new_area_time, self.array_time[self.i] ) # мы выведем в plot
            self.i += 1
            self.array_area = np.append(self.array_area, self.Area) # мы выведем в plot
            self.Area += self.Area
            self.time_0 += self.t_0
            # Необходимо прописать условие ситуации когда массив времени закончился, а цикл еще нет!!!!!

        return self.new_area_time
    
    def movement2D(self, Sun, dt, force ):
        if force == 'ar' :
            self.a = -(6.67 * (10 ** -11) * Sun.M) * self.r 
        if force == '1/r ** n':
            self.n = int(input(' Введите n = '))
            self.a = -(6.67 * (10 ** -11) * Sun.M) * self.r / np.linalg.norm(self.r) ** (self.n + 1)
        if force == 'const':
            self.const_x = int(input(' Введите const \n a_x = '))
            self.const_y = int(input(' a_y = '))
            self.a = np.array([self.const_x, self.const_y])
        # else :
        #     print(f' Введен неизвестный вид поля')

        self.t_0 = dt # const ! НЕ ТРОГАТЬ
        self.t = dt
        self.i = 0
        while self.i < 1000 :
            
            self.i += 1

            self.X = np.append(self.X, self.r[0])
            self.Y = np.append(self.Y, self.r[1])
            self.VX = np.append(self.VX, self.V[0])
            self.VY = np.append(self.VY, self.V[1])
            self.array_time = np.append(self.array_time, self.t)
            self.t += dt

            self.V = self.V + self.a * dt
            self.r = self.r + self.V * dt 
            if force == 'ar':
                self.a = -(6.67 * (10 ** -11) * Sun.M) * self.r  
            if force == '1/r ** n':
                self.a = -(6.67 * (10 ** -11) * Sun.M) * self.r / np.linalg.norm(self.r) ** (self.n + 1) 
            if force == 'const':
                self.a = self.a        
        
        self.result = np.array([self.X, self.Y]) 

        return self.result
    
    def energi(self):

        self.i = 0 
        for self.i in range (len(self.X) - 1 ):

            self.E_k = np.append(self.E_k, (self.VX[self.i]) ** 2  + (self.VY[self.i]) ** 2 * self.m * 0.5)
            self.U = np.append(self.U, ((self.X[self.i]) ** 2  + (self.Y[self.i]) ** 2) ** -0.5 * 6.67 * (10 ** -11) * 2*(10 ** 30) * self.m )

        self.result = self.U + self.E_k

        return self.result
    
    def angular_momentum(self):

        self.array_angular_momentum = np.array([])
        self.i = 0
        for self.i in range(len(self.X) - 1):
            self.r = np.array([self.X[self.i], self.Y[self.i]])
            self.V = np.array([self.VX[self.i], self.VY[self.i]])
            self.L = np.append(self.L, np.cross(self.r , self.V * self.m))
        
        return self.L
    
    def semi_major_axis(self):

        self.array_max_min = np.array([])
        for self.i in range (len(self.X)):
            self.array_max_min = np.append( self.array_max_min, ((self.VX[self.i]) ** 2  + (self.VY[self.i]) ** 2) ** 0.5 ) 

        self.min = np.min(self.array_max_min)
        self.max = np.max(self.array_max_min)

        self.result_funcshion_semi_major_axis = np.array([self.min, self.max, (self.max + self.min) * 0.5 ])
        return self.result_funcshion_semi_major_axis
    
    def curve_parameters(self):
        
        self.help = Planet.semi_major_axis() #функция semi_major_axis применяется к тому обекту к которому применяется функция curve_parameters
        self.b = ((self.Y[0]) ** 2 / (1 - (self.X[0] / self.help[2]) ** 2 )) ** 0.5
        

        # и по поводу резултов, их область видимости в каждом конкретном нетоде класса или шире?
        self.result = np.array([self.help[2], self.b, ])

# Что на счет резултов


Sun = Sun(2*(10 ** 30), 0, 0)  #  1 - масса    2 - x    3 - y 

# Mercury = Planet(6e24, 58e9, 0, 0, 48e3)  #  1 - масса    2 - x    3 - y    4 - v_x    5 -  v_y
Venus = Planet(6e24, 108e9, 0, 0, 35e3) 
Earth = Planet(6e24, 150e9, 0, 0, 30e3)
Mars = Planet(6e24,  228e9, 0, 0, 24e3)
Jupiter = Planet(6e24, 778e9, 0, 0, 13e3)
Saturn = Planet(6e24, 143e10, 0, 0, 969e1)
# Uranus = Planet(6e24, 150e9, 0, 0, 30000)
# Neptune = Planet(6e24, 150e9, 0, 0, 30000)

#--------------------------------------------------------------------------------------------------------------------------------

# R1 = Mercury.array_coordinate(Sun, 1000)
# R2 = Venus.array_coordinate(Sun, 40000)
R3 = Earth.array_coordinate(Sun, 100000)
# R4 = Mars.array_coordinate(Sun, 130000)
R5 = Jupiter.array_coordinate(Sun, 500000)
R6 = Saturn.array_coordinate(Sun, 1000000)

#--------------------------------------------------------------------------------------------------------------------------------

b3 = Earth.f1(Sun, 0)

#--------------------------------------------------------------------------------------------------------------------------------

# L = Jupiter.angular_momentum()

#--------------------------------------------------------------------------------------------------------------------------------

# M = Earth.semi_major_axis()
# print(f' Перицентер Земли = {M[0]} \n Апоцентер Земли = {M[1]} \n Большая полуось а эллипса Земли = {M[2]} \n ')

#--------------------------------------------------------------------------------------------------------------------------------

# E1 = Mercury.energi()

#--------------------------------------------------------------------------------------------------------------------------------

# G1 = Venus.movement2D(Sun, 10000, 'const')

#--------------------------------------------------------------------------------------------------------------------------------

# p = Mercury.area(10 ** 5 , 4e4)                          # 1. начало отсчета времени 2. Время за которое считаем площадь

#--------------------------------------------------------------------------------------------------------------------------------

# fig 1

fig1 = plt.figure()

# plt.plot(R1[0], R1[1], 'purple')
# plt.plot(R2[0], R2[1], 'b')
plt.plot(R3[0], R3[1], 'y')
# plt.plot(R4[0], R4[1], 'r')
plt.plot(R5[0], R5[1], 'g')
plt.plot(R6[0], R6[1], 'black')

#--------------------------------------------------------------------------------------------------------------------------------

# plt.plot(b3[0],b3[1])

#--------------------------------------------------------------------------------------------------------------------------------

# plt.scatter(0, 0)

# fig 2

# fig2 = plt.figure()
# # plt.plot( p , Mercury.array_area , 'o')

# # # fig 3

# # fig3 = plt.figure()
# # plt.plot(G1[0], G1[1], 'b')

# # plt.scatter(108e9, 0)

# # fig 4

# fig4 = plt.figure()
# plt.plot(  Mercury.array_time , E1 , 'b')

# # fig 4

# fig5 = plt.figure()
# plt.plot( Jupiter.array_time, L, 'g')




plt.show()

#--------------------------------------------------------------------------------------------------------------------------------
# Реализовать второй порядок точности 