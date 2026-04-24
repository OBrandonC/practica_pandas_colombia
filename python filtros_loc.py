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

# 1. Nómina Básica: columnas 'Nombre' y 'Salario_COP' para todo el dataset
print("=" * 60)
print("1. NÓMINA BÁSICA")
print("=" * 60)
nomina_basica = df.loc[:, ['Nombre', 'Salario_COP']]
print(nomina_basica)

# 2. Rango Geográfico: filas 10 a 20, columnas 'Ciudad' y 'Edad'
print("\n" + "=" * 60)
print("2. RANGO GEOGRÁFICO (filas 10-20, Ciudad y Edad)")
print("=" * 60)
rango_geografico = df.loc[10:20, ['Ciudad', 'Edad']]
print(rango_geografico)

# 3. Búsqueda Nominal: 'Nombre' como índice, fila completa de 'Elena Marín'
print("\n" + "=" * 60)
print("3. BÚSQUEDA NOMINAL (Elena Marín)")
print("=" * 60)
df_nombre_index = df.set_index('Nombre')
busqueda_nominal = df_nombre_index.loc['Elena Marín']
print(busqueda_nominal)

# 4. Habilidades Maestría: filtrar nivel 'Maestría', mostrar solo 'Experiencia_Años'
print("\n" + "=" * 60)
print("4. HABILIDADES MAESTRÍA")
print("=" * 60)
habilidades_maestria = df.loc[df['Nivel_Estudio'] == 'Maestría', 'Experiencia_Años']
print(habilidades_maestria)

# 5. Región Caribe: filas de 'Barranquilla', desde 'Nivel_Estudio' hasta 'Remoto'
print("\n" + "=" * 60)
print("5. REGIÓN CARIBE (Barranquilla, Nivel_Estudio hasta Remoto)")
print("=" * 60)
region_caribe = df.loc[df['Ciudad'] == 'Barranquilla', 'Nivel_Estudio':'Remoto']
print(region_caribe)

# 6. Presupuesto Itagüí: Salario_COP de profesionales que viven en Itagüí
print("\n" + "=" * 60)
print("6. PRESUPUESTO ITAGÜÍ")
print("=" * 60)
presupuesto_itagui = df.loc[df['Ciudad'] == 'Itagüí', 'Salario_COP']
print(presupuesto_itagui)

# 7. Muestreo Intercalado: filas con índices pares, columnas 'Nombre' y 'Nivel_Estudio'
print("\n" + "=" * 60)
print("7. MUESTREO INTERCALADO (índices pares)")
print("=" * 60)
indices_pares = df.index[df.index % 2 == 0]
muestreo_intercalado = df.loc[indices_pares, ['Nombre', 'Nivel_Estudio']]
print(muestreo_intercalado)

# 8. Veteranía: mayores de 40 años, columnas 'Nombre' y 'Remoto'
print("\n" + "=" * 60)
print("8. VETERANÍA (Edad > 40)")
print("=" * 60)
veterania = df.loc[df['Edad'] > 40, ['Nombre', 'Remoto']]
print(veterania)

# 9. Cierre de Lista: todos los datos de los últimos 5 registros usando etiquetas de índice
print("\n" + "=" * 60)
print("9. CIERRE DE LISTA (últimos 5 registros)")
print("=" * 60)
ultimo_indice = df.index[-1]
inicio_indice = df.index[-5]
cierre_lista = df.loc[inicio_indice:ultimo_indice]
print(cierre_lista)

# 10. Precisión de Años: 10 años exactos de experiencia, mostrar 'Ciudad'
print("\n" + "=" * 60)
print("10. PRECISIÓN DE AÑOS (Experiencia_Años == 10)")
print("=" * 60)
precision_anos = df.loc[df['Experiencia_Años'] == 10, 'Ciudad']
print(precision_anos)
