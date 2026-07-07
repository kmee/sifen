from __future__ import annotations

from enum import Enum

__NAMESPACE__ = "http://ekuatia.set.gov.py/sifen/xsd"


class TdDtipIdrespDeValue(Enum):
    C_DULA_PARAGUAYA = "Cédula paraguaya"
    PASAPORTE = "Pasaporte"
    C_DULA_EXTRANJERA = "Cédula extranjera"
    CARNET_DE_RESIDENCIA = "Carnet de residencia"


class TdDesCondAnt(Enum):
    """
    Descripción de la condición del Anticipo.

    :cvar ANTICIPO_GLOBAL: Corresponde al codigo 1 del campo iCondAnt
    :cvar ANTICIPO_POR_TEM: Corresponde al codigo 2 del campo iCondAnt
    """

    ANTICIPO_GLOBAL = "Anticipo Global"
    ANTICIPO_POR_TEM = "Anticipo por Ítem"


class TdDesForPagValue(Enum):
    EFECTIVO = "Efectivo"
    TRANSFERENCIA_BANCARIA = "Transferencia bancaria"


class TdDesNatVen(Enum):
    """
    Descripcion del vendedor: 1(No contribuyente). 2(Extranjero).
    """

    NO_CONTRIBUYENTE = "No contribuyente"
    EXTRANJERO = "Extranjero"


class TdDesRelMerc(Enum):
    """
    Descripcion del Código de datos de relevancia de las mercaderías :
    1(Tolerancia de quiebra), 2(Tolerancia de merma).
    """

    TOLERANCIA_DE_QUIEBRA = "Tolerancia de quiebra"
    TOLERANCIA_DE_MERMA = "Tolerancia de merma"


class TdDesRespEmiNr(Enum):
    """
    Descripción del Responsable de la emisión de la Nota de Remisión
    Electrónica.
    """

    EMISOR_DE_LA_FACTURA = "Emisor de la factura"
    POSEEDOR_DE_LA_FACTURA_Y_BIENES = "Poseedor de la factura y bienes"
    EMPRESA_TRANSPORTISTA = "Empresa transportista"
    DESPACHANTE_DE_ADUANAS = "Despachante de Aduanas"
    AGENTE_DE_TRANSPORTE_O_INTERMEDIARIO = (
        "Agente de transporte o intermediario"
    )


class TdDesTipCons(Enum):
    """
    Descripción del tipo de constancia.
    """

    CONSTANCIA_DE_NO_SER_CONTRIBUYENTE = "Constancia de no ser contribuyente"
    CONSTANCIA_DE_MICROPRODUCTORES = "Constancia de microproductores"


class TiCondAnt(Enum):
    """
    Condición del Anticipo 1(Global), 2(Por ítem).
    """

    VALUE_1 = 1
    VALUE_2 = 2


class TiForPag(Enum):
    """
    Código de Forma de Pago.
    """

    VALUE_1 = 1
    VALUE_2 = 2
