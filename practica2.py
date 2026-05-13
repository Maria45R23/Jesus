Usuarios = [
    {
        "id": 1,
        "perfil": {
            "nombre": "Andrea Ruiz",
            "edad": 27,
            "contacto": {
                "correo": "andrea.ruiz@example.com",
                "telefono": "4491112233"
            }
        },
        "direccion": {
            "ciudad": "Aguascalientes",
            "pais": "México"
        },
        "cursos": [
            {
                "nombre": "Python Básico",
                "calificacion": 95
            },
            {
                "nombre": "Bases de Datos",
                "calificacion": 88
            }
        ],
        "hobbies": ["leer", "correr", "ajedrez"]
    },
    {
        "id": 2,
        "perfil": {
            "nombre": "Miguel Torres",
            "edad": 34,
            "contacto": {
                "correo": "miguel.torres@example.com",
                "telefono": "4492223344"
            }
        },
        "direccion": {
            "ciudad": "Guadalajara",
            "pais": "México"
        },
        "cursos": [
            {
                "nombre": "JavaScript",
                "calificacion": 90
            },
            {
                "nombre": "React",
                "calificacion": 85
            }
        ],
        "hobbies": ["videojuegos", "fútbol"]
    },
    {
        "id": 3,
        "perfil": {
            "nombre": "Laura Sánchez",
            "edad": 22,
            "contacto": {
                "correo": "laura.sanchez@example.com",
                "telefono": "4493334455"
            }
        },
        "direccion": {
            "ciudad": "Monterrey",
            "pais": "México"
        },
        "cursos": [
            {
                "nombre": "Machine Learning",
                "calificacion": 98
            },
            {
                "nombre": "Python Avanzado",
                "calificacion": 92
            }
        ],
        "hobbies": ["dibujar", "música", "viajar"]
    },
    {
        "id": 4,
        "perfil": {
            "nombre": "Daniel Pérez",
            "edad": 30,
            "contacto": {
                "correo": "daniel.perez@example.com",
                "telefono": "4494445566"
            }
        },
        "direccion": {
            "ciudad": "Querétaro",
            "pais": "México"
        },
        "cursos": [
            {
                "nombre": "DevOps",
                "calificacion": 80
            },
            {
                "nombre": "Docker",
                "calificacion": 87
            }
        ],
        "hobbies": ["gym", "ciclismo"]
    }
]

#How we pass through each dictionary inside the usuarios list?
for i in Usuarios:
    print(i)
    
#Which is the best way to create a new list with all user emails?
emin=[p["perfil"]["contacto"]["correo"] for p in Usuarios] 
print (emin)  

#Which is the best way to create a new list with all user names and cities?
emin2=[[p["perfil"]["nombre"] + "," + p["direccion"]["ciudad"]] for p in Usuarios]
print (emin2)

 
#How we create a filter in python?
#Example: Create a new list with users between 25 and 35 years old.
print("\n\n Filter sin filter ")
emin3=[p["perfil"]["nombre"] for p in Usuarios if 25 <= p["perfil"]["edad"] <= 35]
print (emin3) 

print("\n\nLAMBDAAA Y MAP ")
emin4 = list(filter(lambda p: 25 < p["perfil"]["edad"] < 35, Usuarios))
emin5=[p["perfil"]["nombre"] for p in emin4] 
print (emin5)

print("\n\n ")
#How we create a new list with all course names from all users?
for a in Usuarios["cursos"]:
    a+=1

    emin6=[[p["perfil"]["nombre"] + "," + p["cursos"][a]["nombre"]] for p in Usuarios]
print (emin6)

#How we create a filter with users who have at least one course grade greater than 90?
#Which is the best way to create a new list with each user's name and hobbies?
#How we create a new list with users who live in "México" and have more than 2 hobbies?