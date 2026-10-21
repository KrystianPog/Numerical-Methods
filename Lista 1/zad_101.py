# lista 1 zadanie 1

import numpy as np
import matplotlib.pyplot as plt

def z1(x):
    return (6 - 2*x)/(6 + 4*x + x**2)

def z2(x):
    return (6 - 4*x + x**2)/(6 + 2*x)


#  przybliżenia Padego na jednym rysunku

plt.title('Przybliżenia Padego')
plt.xlabel('x')
plt.ylabel('y')

x = np.linspace(-2,2)
plt.plot(x,z1(x), label=r'$z_1(x)$')
plt.plot(x,z2(x), label=r'$z_2(x)$')

plt.legend()
plt.savefig('Lista 1/wyniki/101a')
plt.show()


#  przybliżenia Padego na oddzielnych rysunkach

plt.suptitle('Przybliżenia Padego')

x = np.linspace(-2,2)
plt.subplot(121)
plt.plot(x,z1(x), label=r'$z_1(x)$')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()

plt.subplot(122)
plt.plot(x,z2(x), label=r'$z_2(x)$', color='C1')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()

plt.savefig('Lista 1/wyniki/101b')
plt.show()


# błędy przybliżeń

plt.suptitle('Błędy bezwzględne przybliżenia Padego')

x = np.linspace(-2,2)
plt.subplot(121)
plt.plot(x,np.abs(z1(x) - np.exp(-x)), label=r'dla $z_1(x)$')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()

plt.subplot(122)
plt.plot(x,np.abs(z2(x) - np.exp(-x)), label=r'dla $z_2(x)$', color='C1')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()

plt.savefig('Lista 1/wyniki/101c')
plt.show()