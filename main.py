from models import *

def ejecutar():
    # Configuración de sedes
    sede1 = Sucursal(1, "Sede Central")
    sede2 = Sucursal(2, "Sede Oriente")
    sedes = [sede1, sede2]
    
    # Lista de 20 Libros
    libros_data = [
        (101, "El Aleph", 1945, "Jorge Luis Borges", "ISBN01", "Ficción"),
        (102, "Rayuela", 1963, "Julio Cortázar", "ISBN02", "Novela"),
        (103, "Pedro Páramo", 1955, "Juan Rulfo", "ISBN03", "Realismo Mágico"),
        (104, "Cien Años de Soledad", 1967, "Gabriel García Márquez", "ISBN04", "Novela"),
        (105, "La Tregua", 1960, "Mario Benedetti", "ISBN05", "Drama"),
        (106, "Ficciones", 1944, "Jorge Luis Borges", "ISBN06", "Cuento"),
        (107, "Los Pasos Perdidos", 1953, "Alejo Carpentier", "ISBN07", "Novela"),
        (108, "Sobre Héroes y Tumbas", 1961, "Ernesto Sabato", "ISBN08", "Novela"),
        (109, "La Ciudad y los Perros", 1963, "Mario Vargas Llosa", "ISBN09", "Novela"),
        (110, "Abaddón el exterminador", 1974, "Ernesto Sabato", "ISBN10", "Novela"),
        (111, "2666", 2004, "Roberto Bolaño", "ISBN11", "Novela"),
        (112, "Los Detectives Salvajes", 1998, "Roberto Bolaño", "ISBN12", "Novela"),
        (113, "El Túnel", 1948, "Ernesto Sabato", "ISBN13", "Psicológico"),
        (114, "La Fiesta del Chivo", 2000, "Mario Vargas Llosa", "ISBN14", "Histórica"),
        (115, "Doña Bárbara", 1929, "Rómulo Gallegos", "ISBN15", "Clásico"),
        (116, "Desolación", 1922, "Gabriela Mistral", "ISBN16", "Poesía"),
        (117, "Residencia en la Tierra", 1933, "Pablo Neruda", "ISBN17", "Poesía"),
        (118, "El Laberinto de la Soledad", 1950, "Octavio Paz", "ISBN18", "Ensayo"),
        (119, "Huasipungo", 1934, "Jorge Icaza", "ISBN19", "Indigenismo"),
        (120, "Confieso que he vivido", 1974, "Pablo Neruda", "ISBN20", "Memorias")
    ]

    for i, d in enumerate(libros_data):
        sedes[i % 2].catalogoLocal.append(Libro(*d))

    admin = Bibliotecario("Bibliotecario_Jefe", 1)
    cat = Catálogo(sedes)

    print("="*60)
    print("      SISTEMA DE GESTIÓN BIBLIOTECARIA")
    print("="*60)
    nombre_user = input("Ingrese su nombre de usuario: ")
    usuario = Usuario(nombre_user, 500)
    print(f"\nBienvenido, {usuario.nombre}.")

    while True:
        print("\n" + "="*85)
        print(f"{'BIBLIOTECA DIGITAL':^85}")
        print("="*85)
        print("1. Ver Catálogo")
        print("2. Buscar por Título")
        print("3. Buscar por Autor")
        print("4. Solicitar Préstamo")
        print("5. Aplicar Sanción")
        print("6. Salir")
        
        op = input("\nSeleccione una opción: ")

        if op == "1":
            print(f"\n{'ID':<5} | {'TÍTULO':<25} | {'AUTOR':<22} | {'SEDE':<14} | {'ESTADO'}")
            print("-" * 85)
            for s in sedes:
                for m in s.catalogoLocal:
                    estado = "DISPONIBLE" if m.disponible else "PRESTADO"
                    autor = m.autor if isinstance(m, Libro) else "N/A"
                    print(f"{m.idMaterial:<5} | {m.titulo[:25]:<25} | {autor[:22]:<22} | {s.nombre:<14} | {estado}")

        elif op == "2":
            query = input("Título a buscar: ")
            res = cat.buscarEnTodasSucursales(query)
            for m, s_nom in res:
                est = "Disponible" if m.disponible else "Prestado"
                print(f"-> {m.titulo} (ID: {m.idMaterial}) en {s_nom} | Estado: {est}")

        elif op == "3":
            autor_q = input("Nombre del autor: ")
            res = cat.buscarPorAutor(autor_q)
            for lib in res:
                est = "Disponible" if lib.disponible else "Prestado"
                print(f"-> {lib.titulo} ({lib.añoPublicacion}) | Estado: {est}")

        elif op == "4":
            if usuario.bloqueado:
                print("¡ERROR! Su usuario está BLOQUEADO. No puede realizar préstamos.")
                continue
            try:
                id_sel = int(input("Ingrese ID del libro: "))
                mat = next((m for s in sedes for m in s.catalogoLocal if m.idMaterial == id_sel), None)
                if mat:
                    p = admin.gestionarPrestamo(usuario, mat)
                    if p: print(f"¡Éxito! Préstamo registrado hasta: {p.fechaDevolucion}")
                    else: print("Error: El libro no está disponible o alcanzó su límite.")
                else: print("ID no encontrado.")
            except ValueError: print("ID inválido.")

        elif op == "5":
            motivo = input("Motivo de la sanción: ")
            p_sancion = Penalizacion(0, motivo)
            p_sancion.bloquearUsuario(usuario)
            print(f"Sanción aplicada: {usuario.nombre} ha sido BLOQUEADO del sistema.")

        elif op == "6":
            print(f"Cerrando sistema. ¡Hasta pronto {usuario.nombre}!")
            break


if __name__ == "__main__":
    ejecutar()