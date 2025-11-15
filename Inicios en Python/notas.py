nota1= float(input('Introduce la nota del alumno 1: '))
nota2= float(input('Introduce la nota del alumno 2: '))
nota3= float(input('Introduce la nota del alumno 3: '))
numAlumnos = 3
def sumarMedia(n1, n2, n3) :
    return (n1 + n2 + n3) / numAlumnos

print('Nota media de los alumnos:', sumarMedia(nota1,nota2,nota3))


