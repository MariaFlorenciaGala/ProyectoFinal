from jsonschema import validate, ValidationError, FormatChecker

#Recibe el json que manda el usuario y lo compara con el schema
def validar_contra_schema(datos, schema):
    try:
        #Validate revisa que cumpla con las reglas del esquema como campos requeridos
        validate(
            instance=datos,
            schema=schema,
            #Controla los formatos de los campos
            format_checker=FormatChecker())
    #Retora True sin mensaje o False con el mensaje de error
        return True, None
    except ValidationError as error:
        return False, error.message
        