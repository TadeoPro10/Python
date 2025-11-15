a = 214
b = 20

print(bin(a))
print(bin(b))

print("\nConjunción (and) con el operador &")
operacion_and = a & b
print(bin(operacion_and))

print("\nDisyunción (or) con el operador |")
operacion_or = a | b
print(bin(operacion_or))

print("\nOr exclusivo (xor) con el operador ^")
operacion_xor = a ^ b
print(bin(operacion_xor))

print("\nNegación (not) con el operador ~ (~a= -a - 1)")
operacion_not = ~a
print(operacion_not)
print(bin(operacion_not))