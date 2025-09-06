Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# Temperaturas por ciudad, semana y día usando diccionarios
temperaturas = [
    [   # Puyo
        [   # Semana 1
            {"day": "Lunes", "temp": 24},
            {"day": "Martes", "temp": 25},
            {"day": "Miércoles", "temp": 23},
            {"day": "Jueves", "temp": 26},
            {"day": "Viernes", "temp": 24},
            {"day": "Sábado", "temp": 25},
            {"day": "Domingo", "temp": 23}
        ],
        [   # Semana 2
            {"day": "Lunes", "temp": 25},
            {"day": "Martes", "temp": 24},
            {"day": "Miércoles", "temp": 26},
            {"day": "Jueves", "temp": 27},
            {"day": "Viernes", "temp": 25},
            {"day": "Sábado", "temp": 26},
            {"day": "Domingo", "temp": 24}
        ],
        [   # Semana 3
            {"day": "Lunes", "temp": 26},
            {"day": "Martes", "temp": 25},
            {"day": "Miércoles", "temp": 27},
            {"day": "Jueves", "temp": 28},
            {"day": "Viernes", "temp": 26},
            {"day": "Sábado", "temp": 27},
            {"day": "Domingo", "temp": 25}
        ]
    ],
    [   # Lago Agrio
        [   # Semana 1
            {"day": "Lunes", "temp": 28},
            {"day": "Martes", "temp": 29},
            {"day": "Miércoles", "temp": 30},
            {"day": "Jueves", "temp": 29},
            {"day": "Viernes", "temp": 28},
            {"day": "Sábado", "temp": 30},
            {"day": "Domingo", "temp": 29}
        ],
        [   # Semana 2
            {"day": "Lunes", "temp": 29},
            {"day": "Martes", "temp": 30},
            {"day": "Miércoles", "temp": 31},
            {"day": "Jueves", "temp": 30},
            {"day": "Viernes", "temp": 29},
            {"day": "Sábado", "temp": 30},
            {"day": "Domingo", "temp": 28}
        ],
        [   # Semana 3
            {"day": "Lunes", "temp": 30},
            {"day": "Martes", "temp": 31},
            {"day": "Miércoles", "temp": 32},
            {"day": "Jueves", "temp": 31},
            {"day": "Viernes", "temp": 30},
            {"day": "Sábado", "temp": 31},
            {"day": "Domingo", "temp": 29}
        ]
    ],
    [   # Tena
        [   # Semana 1
            {"day": "Lunes", "temp": 27},
            {"day": "Martes", "temp": 26},
...             {"day": "Miércoles", "temp": 27},
...             {"day": "Jueves", "temp": 28},
...             {"day": "Viernes", "temp": 27},
...             {"day": "Sábado", "temp": 26},
...             {"day": "Domingo", "temp": 27}
...         ],
...         [   # Semana 2
...             {"day": "Lunes", "temp": 28},
...             {"day": "Martes", "temp": 27},
...             {"day": "Miércoles", "temp": 28},
...             {"day": "Jueves", "temp": 29},
...             {"day": "Viernes", "temp": 28},
...             {"day": "Sábado", "temp": 27},
...             {"day": "Domingo", "temp": 28}
...         ],
...         [   # Semana 3
...             {"day": "Lunes", "temp": 29},
...             {"day": "Martes", "temp": 28},
...             {"day": "Miércoles", "temp": 29},
...             {"day": "Jueves", "temp": 30},
...             {"day": "Viernes", "temp": 29},
...             {"day": "Sábado", "temp": 28},
...             {"day": "Domingo", "temp": 29}
...         ]
... 
... 
...     ]
... ]
... 
... # Nombres de ciudades
... nombres_ciudades = ["Puyo", "Lago Agrio", "Tena"]
... 
... # Calcular y mostrar promedio por ciudad y semana
... for i, ciudad in enumerate(temperaturas):
...     print(f"\nCiudad: {nombres_ciudades[i]}")
...     for j, semana in enumerate(ciudad):
...         suma = 0
...         for dia in semana:
...             suma += dia['temp']
...         promedio = suma / len(semana)
        print(f"  Semana {j+1}: Promedio = {promedio:.2f} °C")
