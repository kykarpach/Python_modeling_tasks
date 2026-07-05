import numpy as np
import matplotlib.pyplot as plt


phi = np.linspace(0, np.pi * 200, 100_000 )

#1
plt.subplot (331)
plt.plot(np.sin(phi), np.sin(2 * phi + np.pi / 4), 'b')
plt.grid(which = 'major' )
plt.xlim(-3, 3)
plt.ylim(-3, 3)
plt.axis('equal')

#2
plt.subplot(332)
plt.plot(np.sin(phi),  np.sin(2 * phi + np.pi / 2) ,'r')
plt.grid(which = 'major' )
plt.xlim(-3, 3)
plt.ylim(-3, 3)
plt.axis('equal')

#3
plt.subplot(333)
plt.plot(np.sin(phi), np.sin(phi) , 'g')
plt.grid(which = 'major' )

#4
plt.subplot(334)
plt.plot(np.sin(7 * phi), np.sin( np.pi * phi + np.pi ), 'black')
plt.grid(which = 'major' )

#5
plt.subplot(335)
plt.plot(np.sin(phi))
plt.plot(np.sin(phi + np.pi / 4))
plt.plot(np.sin(2 * phi))
plt.plot(np.sin(3 * phi + np.pi/2))
plt.grid(which = 'major' )
plt.axis([0,60,-2,2])

plt.show()