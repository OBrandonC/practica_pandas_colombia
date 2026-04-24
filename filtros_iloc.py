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

# 1. Primeros Registros: primeras 5 filas (posiciones 0 a 4)
print("=" * 60)
print("1. PRIMEROS REGISTROS (filas 0-4)")
print("=" * 60)
primeros_registros = df.iloc[0:5]
print(primeros_registros)

# 2. Punto Central: todos los datos de la fila en la posición 24
print("\n" + "=" * 60)
print("2. PUNTO CENTRAL (fila posición 24)")
print("=" * 60)
punto_central = df.iloc[24]
print(punto_central)

# 3. Columnas Alternas: columnas en índices 0, 2 y 5 para las primeras 10 filas
print("\n" + "=" * 60)
print("3. COLUMNAS ALTERNAS (columnas 0, 2, 5 — primeras 10 filas)")
print("=" * 60)
columnas_alternas = df.iloc[:10, [0, 2, 5]]
print(columnas_alternas)

# 4. Dato Específico: valor de la celda en la fila 10, columna 3
print("\n" + "=" * 60)
print("4. DATO ESPECÍFICO (fila 10, columna 3)")
print("=" * 60)
dato_especifico = df.iloc[10, 3]
print(dato_especifico)

# 5. Último Decil: últimas 10 filas usando slicing negativo
print("\n" + "=" * 60)
print("5. ÚLTIMO DECIL (últimas 10 filas)")
print("=" * 60)
ultimo_decil = df.iloc[-10:]
print(ultimo_decil)

# 6. Subsección de Matriz: filas 15 a 25, columnas 1 a 4
print("\n" + "=" * 60)
print("6. SUBSECCIÓN DE MATRIZ (filas 15-25, columnas 1-4)")
print("=" * 60)
subseccion_matriz = df.iloc[15:26, 1:5]
print(subseccion_matriz)

# 7. Propiedades Finales: todas las filas, solo las últimas 2 columnas
print("\n" + "=" * 60)
print("7. PROPIEDADES FINALES (todas las filas, últimas 2 columnas)")
print("=" * 60)
propiedades_finales = df.iloc[:, -2:]
print(propiedades_finales)

# 8. Muestreo Estratificado: filas 0, 10, 20, 30, 40 y columnas 0 y 5
print("\n" + "=" * 60)
print("8. MUESTREO ESTRATIFICADO (filas 0,10,20,30,40 — columnas 0 y 5)")
print("=" * 60)
muestreo_estratificado = df.iloc[[0, 10, 20, 30, 40], [0, 5]]
print(muestreo_estratificado)

# 9. Segmento Final: primeras 3 columnas de las últimas 10 filas (40 a 50)
print("\n" + "=" * 60)
print("9. SEGMENTO FINAL (filas 40-50, primeras 3 columnas)")
print("=" * 60)
segmento_final = df.iloc[40:50, :3]
print(segmento_final)

# 10. Inversión: vista del DataFrame con las filas en orden inverso
print("\n" + "=" * 60)
print("10. INVERSIÓN (filas en orden inverso)")
print("=" * 60)
inversion = df.iloc[::-1]
print(inversion)
