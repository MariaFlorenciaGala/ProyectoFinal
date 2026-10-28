# api/models/base.py
from jsonschema import validate, ValidationError, FormatChecker


class ModeloBase:
    # Cada subclase debe definir estos dos atributos:
    schema = None        # JSON Schema (contrato público)
    _columna_de = None   # mapeo campo de API -> columna de BD (interno)

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)

        if cls.schema is None or cls._columna_de is None:
            raise NotImplementedError(
                f"{cls.__name__} debe definir 'schema' y '_columna_de'"
            )

        cls._campos = list(cls.schema["properties"].keys())

        if set(cls._campos) != set(cls._columna_de):
            raise ValueError(
                f"{cls.__name__}: los campos del schema {sorted(cls._campos)} "
                f"no coinciden con los del mapeo {sorted(cls._columna_de)}"
            )

    @classmethod
    def validar(cls, datos):
        try:
            validate(instance=datos, schema=cls.schema, format_checker=FormatChecker())
            return True, None
        except ValidationError as error:
            return False, error.message

    def __init__(self, fila_dict):
        self._id = fila_dict["id"]
        self._datos = {
            campo: fila_dict[columna]
            for campo, columna in self._columna_de.items()
        }

    def to_json(self):
        return {"id": self._id, **self._datos}