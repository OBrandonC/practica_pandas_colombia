import pandas as pd

data = {
    'Nombre': [
        'Juan Gómez', 'Elena Marín', 'Carlos Ruiz', 'Diana Toro', 'Andrés Felipe', 'Sofía Mesa', 'Mateo Cano', 'Laura Gil', 'Diego León', 'Sara Ortiz',
        'Luis Ángel', 'Marta Lucía', 'Hugo Posada', 'Paula Ríos', 'Simón Vélez', 'Valentina Paz', 'Jorge Eli', 'Camila Luz', 'Samuel Sol', 'Valeria Mar',
        'Ricardo Rey', 'Patricia San', 'Fernando Joy', 'Gloria Esperanza', 'Oscar Darío', 'Clara Inés', 'Iván René', 'Beatriz Pin', 'Mauricio Al', 'Claudia Sol',
        'Gabriel Jaime', 'Adriana María', 'Wilson Fer', 'Sandra Milena', 'Jairo Hernán', 'Natalia Andrea', 'César Augusto', 'Yolanda Estela', 'Héctor Fabio', 'Mónica Liz',
        'Ramiro José', 'Tatiana Marcela', 'Álvaro Javier', 'Lina Fernanda', 'Gonzalo Antonio', 'Angélica María', 'Esteban David', 'Silvia Juliana', 'Roberto Carlos', 'Ximena Paz'
    ],
    'Edad': [25, 34, 45, 28, 31, 23, 48, 29, 37, 26, 52, 41, 33, 27, 30, 24, 48, 32, 29, 35, 39, 44, 27, 50, 31, 36, 42, 28, 33, 46, 29, 38, 43, 31, 47, 25, 34, 41, 55, 30, 37, 26, 44, 28, 51, 32, 24, 33, 49, 27],
    'Ciudad': ['Medellín', 'Bogotá', 'Cali', 'Barranquilla', 'Medellín', 'Envigado', 'Bogotá', 'Sabaneta', 'Pereira', 'Bucaramanga', 'Medellín', 'Cali', 'Bogotá', 'Medellín', 'Itagüí', 'Cali', 'Barranquilla', 'Medellín', 'Bogotá', 'Cali', 'Medellín', 'Bogotá', 'Mani', 'Barranquilla', 'Medellín', 'Bogotá', 'Cali', 'Medellín', 'Bogotá', 'Cali', 'Medellín', 'Bogotá', 'Mani', 'Barranquilla', 'Medellín', 'Bogotá', 'Cali', 'Medellín', 'Bogotá', 'Cali', 'Medellín', 'Bogotá', 'Mani', 'Barranquilla', 'Medellín', 'Bogotá', 'Cali', 'Medellín', 'Bogotá', 'Cali'],
    'Nivel_Estudio': ['Pregrado', 'Maestría', 'Doctorado', 'Tecnología', 'Especialización', 'Pregrado', 'Tecnología', 'Doctorado', 'Maestría', 'Especialización', 'Tecnología', 'Pregrado', 'Maestría', 'Doctorado', 'Especialización', 'Pregrado', 'Tecnología', 'Maestría', 'Especialización', 'Doctorado', 'Pregrado', 'Tecnología', 'Maestría', 'Doctorado', 'Especialización', 'Pregrado', 'Tecnología', 'Maestría', 'Doctorado', 'Especialización', 'Pregrado', 'Tecnología', 'Maestría', 'Doctorado', 'Especialización', 'Pregrado', 'Tecnología', 'Maestría', 'Doctorado', 'Especialización', 'Pregrado', 'Tecnología', 'Maestría', 'Doctorado', 'Especialización', 'Pregrado', 'Tecnología', 'Maestría', 'Doctorado', 'Especialización'],
    'Experiencia_Años': [2, 8, 15, 4, 7, 1, 12, 5, 10, 3, 20, 14, 9, 4, 6, 2, 18, 6, 5, 9, 11, 16, 3, 22, 7, 10, 15, 4, 8, 17, 5, 12, 14, 6, 19, 2, 9, 13, 25, 7, 12, 3, 16, 5, 20, 8, 2, 11, 23, 6],
    'Salario_COP': [3500000, 7500000, 15000000, 5200000, 8000000, 3100000, 12000000, 4800000, 9000000, 2500000, 18000000, 13000000, 8200000, 5500000, 4500000, 3200000, 11000000, 7000000, 4200000, 9500000, 6000000, 14000000, 3800000, 20000000, 7500000, 8800000, 12000000, 5000000, 9500000, 16500000, 3800000, 9500000, 13000000, 6000000, 18000000, 3000000, 8000000, 12000000, 22000000, 6500000, 10000000, 3500000, 14000000, 4800000, 19000000, 7200000, 2800000, 9000000, 21000000, 5500000],
    'Remoto': [True, False, False, True, True, False, True, False, False, True, False, False, True, False, True, False, True, False, False, True, False, False, True, False, True, False, False, True, False, True, False, False, True, False, False, True, False, True, False, False, True, False, True, False, False, True, False, False, True, False]
}

df = pd.DataFrame(data)

# 1. Altos Ingresos: profesionales con salario superior a 10.000.000
print("=" * 60)
print("1. ALTOS INGRESOS (Salario > 10,000,000)")
print("=" * 60)
altos_ingresos = df[df['Salario_COP'] > 10000000]
print(altos_ingresos)

# 2. Sede Principal: empleados cuya ciudad sea 'Medellín'
print("\n" + "=" * 60)
print("2. SEDE PRINCIPAL (Ciudad == 'Medellín')")
print("=" * 60)
sede_principal = df[df['Ciudad'] == 'Medellín']
print(sede_principal)

# 3. Experiencia Sénior: personas con más de 15 años de experiencia
print("\n" + "=" * 60)
print("3. EXPERIENCIA SÉNIOR (Experiencia_Años > 15)")
print("=" * 60)
experiencia_senior = df[df['Experiencia_Años'] > 15]
print(experiencia_senior)

# 4. Investigación Remota: doctores que trabajen de forma remota
print("\n" + "=" * 60)
print("4. INVESTIGACIÓN REMOTA (Doctorado y Remoto == True)")
print("=" * 60)
investigacion_remota = df[(df['Nivel_Estudio'] == 'Doctorado') & (df['Remoto'] == True)]
print(investigacion_remota)

# 5. Segmento Joven: personas con edades entre 25 y 30 años inclusive
print("\n" + "=" * 60)
print("5. SEGMENTO JOVEN (25 <= Edad <= 30)")
print("=" * 60)
segmento_joven = df[(df['Edad'] >= 25) & (df['Edad'] <= 30)]
print(segmento_joven)

# 6. Optimización en Bogotá: ganen menos de 4.000.000 y vivan en 'Bogotá'
print("\n" + "=" * 60)
print("6. OPTIMIZACIÓN EN BOGOTÁ (Ciudad == 'Bogotá' y Salario < 4,000,000)")
print("=" * 60)
optimizacion_bogota = df[(df['Salario_COP'] < 4000000) & (df['Ciudad'] == 'Bogotá')]
print(optimizacion_bogota)

# 7. Especialistas Valle: profesionales de 'Cali' con nivel 'Especialización'
print("\n" + "=" * 60)
print("7. ESPECIALISTAS VALLE (Ciudad == 'Cali' y Nivel_Estudio == 'Especialización')")
print("=" * 60)
especialistas_valle = df[(df['Ciudad'] == 'Cali') & (df['Nivel_Estudio'] == 'Especialización')]
print(especialistas_valle)

# 8. Altos Salarios Junior: experiencia < 5 años y salario > 4.000.000
print("\n" + "=" * 60)
print("8. ALTOS SALARIOS JUNIOR (Experiencia < 5 años y Salario > 4,000,000)")
print("=" * 60)
altos_salarios_junior = df[(df['Experiencia_Años'] < 5) & (df['Salario_COP'] > 4000000)]
print(altos_salarios_junior)

# 9. Nivel Técnico: nivel de estudio 'Tecnología' o 'Pregrado'
print("\n" + "=" * 60)
print("9. NIVEL TÉCNICO (Nivel_Estudio == 'Tecnología' o 'Pregrado')")
print("=" * 60)
nivel_tecnico = df[(df['Nivel_Estudio'] == 'Tecnología') | (df['Nivel_Estudio'] == 'Pregrado')]
print(nivel_tecnico)

# 10. Presencialidad Santander: empleados de 'Bucaramanga' con modalidad presencial
print("\n" + "=" * 60)
print("10. PRESENCIALIDAD SANTANDER (Ciudad == 'Bucaramanga' y Remoto == False)")
print("=" * 60)
presencialidad_santander = df[(df['Ciudad'] == 'Bucaramanga') & (df['Remoto'] == False)]
print(presencialidad_santander)
