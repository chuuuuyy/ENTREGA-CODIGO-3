from datetime import date, timedelta

# 1. Módulo de Materiales (Herencia)
class Material:
    def __init__(self, idMaterial: int, titulo: str, añoPublicacion: int):
        self.idMaterial = idMaterial
        self.titulo = titulo
        self.añoPublicacion = añoPublicacion
        self.disponible = True

class Libro(Material):
    def __init__(self, idMaterial, titulo, añoPublicacion, autor: str, isbn: str, genero: str):
        super().__init__(idMaterial, titulo, añoPublicacion)
        self.autor = autor
        self.isbn = isbn
        self.genero = genero

class Revista(Material):
    def __init__(self, idMaterial, titulo, añoPublicacion, edicion: int, periodicidad: str):
        super().__init__(idMaterial, titulo, añoPublicacion)
        self.edicion = edicion
        self.periodicidad = periodicidad

class MaterialDigital(Material):
    def __init__(self, idMaterial, titulo, añoPublicacion, tipoArchivo: str, urlDescarga: str, tamañoMB: float):
        super().__init__(idMaterial, titulo, añoPublicacion)
        self.tipoArchivo = tipoArchivo
        self.urlDescarga = urlDescarga
        self.tamañoMB = tamañoMB

# 2. Módulo de Usuarios y Sedes
class Persona:
    def __init__(self, nombre: str, idPersona: int):
        self.nombre = nombre
        self.idPersona = idPersona

class Usuario(Persona):
    def __init__(self, nombre, idPersona, limitePrestamos: int = 3):
        super().__init__(nombre, idPersona)
        self.limitePrestamos = limitePrestamos
        self.listaActiva = []
        self.bloqueado = False

class Bibliotecario(Persona):
    def gestionarPrestamo(self, usuario: Usuario, material: Material):
        if material.disponible and len(usuario.listaActiva) < usuario.limitePrestamos and not usuario.bloqueado:
            nuevo_p = Prestamo(len(usuario.listaActiva) + 100, usuario, material)
            usuario.listaActiva.append(nuevo_p)
            material.disponible = False
            return nuevo_p
        return None

    def transferirMaterial(self, material: Material, sucursalOrigen, sucursalDestino):
        if material in sucursalOrigen.catalogoLocal:
            sucursalOrigen.catalogoLocal.remove(material)
            sucursalDestino.catalogoLocal.append(material)
            return True
        return False

class Sucursal:
    def __init__(self, idSucursal: int, nombre: str):
        self.idSucursal = idSucursal
        self.nombre = nombre
        self.catalogoLocal = []

# 3. Gestión de Préstamos y Penalizaciones
class Prestamo:
    def __init__(self, idPrestamo: int, usuario: Usuario, material: Material):
        self.idPrestamo = idPrestamo
        self.fechaInicio = date.today()
        self.fechaDevolucion = date.today() + timedelta(days=7)
        self.usuario = usuario
        self.material = material

class Penalizacion:
    def __init__(self, monto: float, motivo: str):
        self.monto = monto
        self.motivo = motivo
        self.pagada = False

    def calcularMulta(self, dias_retraso: int):
        self.monto = float(dias_retraso * 10)
        return self.monto

    def bloquearUsuario(self, usuario: Usuario):
        usuario.bloqueado = True

class Catálogo:
    def __init__(self, lista_sedes: list):
        self.sedes = lista_sedes

    def buscarPorAutor(self, autor: str):
        encontrados = []
        for s in self.sedes:
            for m in s.catalogoLocal:
                if isinstance(m, Libro) and autor.lower() in m.autor.lower():
                    encontrados.append(m)
        return encontrados

    def buscarEnTodasSucursales(self, titulo: str):
        encontrados = []
        for s in self.sedes:
            for m in s.catalogoLocal:
                if titulo.lower() in m.titulo.lower():
                    encontrados.append((m, s.nombre))
        return encontrados