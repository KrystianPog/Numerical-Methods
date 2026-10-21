# lista 1 zadanie 4

znak = '0'
wykładnik = '01111111'
część_ułamkowa = '10110011001100110011001'

mantysa = 1
for i in range(len(część_ułamkowa)):
    mantysa += int(część_ułamkowa[i]) * 2**(-(i+1))

przybliżenie = (-1)**(int(znak)) * mantysa * 2**(int(wykładnik,2)-127)

print(f'Przybliżenie to: {przybliżenie}')
print(f'Błąd bezwzględny to: {abs(przybliżenie - 1.7)}')
print(f'Błąd względny to: {abs(przybliżenie - 1.7)/abs(1.7)}')