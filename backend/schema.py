"""Contrato de entrada do modelo: campos, limites e validação."""

MACHINE_TYPES = ("L", "M", "H")

# campo da API: (coluna do dataset, mínimo, máximo)
NUMERIC_FIELDS = {
    "air_temperature": ("Air temperature [K]", 290.0, 310.0),
    "process_temperature": ("Process temperature [K]", 300.0, 320.0),
    "rotational_speed": ("Rotational speed [rpm]", 1000.0, 3000.0),
    "torque": ("Torque [Nm]", 0.0, 80.0),
    "tool_wear": ("Tool wear [min]", 0.0, 260.0),
}


def to_model_row(payload):
    """Valida os dados recebidos e devolve uma linha no formato do modelo.

    Levanta ValueError com uma mensagem legível quando a entrada é inválida.
    """
    if not isinstance(payload, dict):
        raise ValueError("Envie um objeto JSON com os dados da máquina.")

    machine_type = payload.get("type")
    if machine_type not in MACHINE_TYPES:
        raise ValueError("O campo 'type' deve ser L, M ou H.")

    row = {"Type": machine_type}
    for field, (column, minimum, maximum) in NUMERIC_FIELDS.items():
        value = payload.get(field)
        is_number = isinstance(value, (int, float)) and not isinstance(value, bool)
        if not is_number or not minimum <= value <= maximum:
            raise ValueError(
                f"O campo '{field}' deve ser um número entre {minimum:g} e {maximum:g}."
            )
        row[column] = float(value)
    return row
