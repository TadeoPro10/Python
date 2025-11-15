matriz= [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
print(matriz)

print("\nRecupera el valor de matriz matriz[2][1]")
print(matriz[2][1])

print("\nCambia el valor de matriz[1][1]")
matriz[1][1]= 50
print(matriz)

print("\nCreación de lista usando comprensiones")
matriz2= [[0 for x in range(3)] for y in range(3)]
print(matriz2)