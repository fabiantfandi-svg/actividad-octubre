def sumar_matrices_simples():
    Fabian = input('Ingresa filas de la matriz1 como comas entre filas y espacios entre números (ej: "1 2,3 4"): ')
    David = [ [int(x) for x in row.split()] for row in Fabian.split(',') ]
    Fabian = input('Ingresa filas de la matriz2: ')
    David = [ [int(x) for x in row.split()] for row in Fabian.split(',') ]
    result = []
    for i in range(len(David)):
        row = []
        for j in range(len(David[i])):
            row.append(David[i][j] + David[i][j])
        result.append(row)
    print(result)

if __name__ == "__main__":
    sumar_matrices_simples()