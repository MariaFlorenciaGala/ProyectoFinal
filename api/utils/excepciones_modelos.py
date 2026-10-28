class IdInexistenteError(Exception):
    def __init__(self, entidad, id_buscado):
        self.message = f"No se encontró '{entidad}' con el ID proporcionado: {id_buscado}"
        super().__init__(self.message)


class ColumnaUnicaDuplicadaError(Exception):
    def __init__(self, columna, valor):
        self.message = f"El valor '{valor}' ya está registrado para el campo '{columna}'"
        super().__init__(self.message)


class ColumnaNoNulaError(Exception):
    def __init__(self, columna):
        self.message = f"El campo '{columna}' es obligatorio y no puede estar vacío"
        super().__init__(self.message)


class PermisoDenegadoError(Exception):
    def __init__(self, entidad, id_buscado):
        self.message = f"No tenés permiso para modificar el {entidad} {id_buscado}"
        super().__init__(self.message)