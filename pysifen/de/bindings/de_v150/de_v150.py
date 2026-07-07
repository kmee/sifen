from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum

from xsdata.models.datatype import XmlDate

from pysifen.CommonMixin import CommonMixin
from pysifen.de.bindings.de_v150.de_types_v150 import (
    TcCatIsc,
    TcCondNeg,
    TcTasaIsc,
    TdCondTiCam,
    TdDcondCred,
    TdDcondOpe,
    TdDesAfecIva,
    TdDesCatIsc,
    TdDesCondAnt,
    TdDesDenTarjValue,
    TdDesForPagValue,
    TdDesIndPresValue,
    TdDesModTrans,
    TdDesMotEmi,
    TdDesNatVen,
    TdDesRelMerc,
    TdDesRespEmiNr,
    TdDesTiDe,
    TdDesTimp,
    TdDesTiPagValue,
    TdDesTipComValue,
    TdDesTipCons,
    TdDesTipDocAso,
    TdDesTipEmi,
    TdDesTipoDoc,
    TdDesTipOpVn,
    TdDesTiTran,
    TdDesTtrans,
    TdDmotivTrasValue,
    TdDtipDoc,
    TdDtipDocRecValue,
    TdDtipIdrespDeValue,
    TdTipCons,
    TiAfecIva,
    TiCondAnt,
    TiCondOpe,
    TiDenTarj,
    TiForPag,
    TiForProPa,
    TiModTrans,
    TiMotivTras,
    TiRespEmiNr,
    TiRespFlete,
    TiTimp,
    TiTiPago,
    TiTipCom,
    TiTipDocAso,
    TiTipoDoc,
    TiTipOpVn,
    TiTtrans,
)
from pysifen.de.bindings.de_v150.departamentos_v141 import (
    TDepartamentos,
    TDesDepartamento,
)
from pysifen.de.bindings.de_v150.monedas_v150 import CMondT
from pysifen.de.bindings.de_v150.paises_v100 import PaisType
from pysifen.de.bindings.de_v150.unidades_medida_v141 import (
    TcUniMed,
    TdDesUniMed,
)
from pysifen.de.bindings.de_v150.xmldsig_core_schema import Signature

__NAMESPACE__ = "http://ekuatia.set.gov.py/sifen/xsd"


@dataclass(kw_only=True)
class TgActEco(CommonMixin):
    """
    Grupo de Campos de la Actividad Economica.
    """

    class Meta:
        name = "tgActEco"

    cActEco: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 8,
            "pattern": r"[0-9A-Z]{1,8}",
        }
    )
    dDesActEco: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 300,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )


class TgCamCargICarCarga(Enum):
    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3


class TgCamCargValue(Enum):
    MERCADER_AS_CON_CADENA_DE_FR_O = "Mercaderías con cadena de frío"
    CARGA_PELIGROSA = "Carga peligrosa"


@dataclass(kw_only=True)
class TgCamFuFd(CommonMixin):
    """
    Campos fuera de la firma digital.

    :ivar dCarQR: Caracteres correspondiente al codigo QR
    :ivar dInfAdic: Información adicional de interés para el emisor
    """

    class Meta:
        name = "tgCamFuFD"

    dCarQR: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 100,
            "max_length": 600,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dInfAdic: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 5000,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )


@dataclass(kw_only=True)
class TgCompPub(CommonMixin):
    """
    Campos que describen informaciones de compras publicas.
    """

    class Meta:
        name = "tgCompPub"

    dModCont: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "length": 2,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dEntCont: str = field(
        metadata={
            "name": "dEntCont ",
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": "1",
            "pattern": r"[0-9]{5}",
        }
    )
    dAnoCont: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 2,
        }
    )
    dSecCont: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": "1",
            "pattern": r"[0-9]{7}",
        }
    )
    dFeCodCont: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        }
    )


@dataclass(kw_only=True)
class TgGrupAdi(CommonMixin):
    """
    Grupo de datos adicionales de uso comercial.

    :ivar dCiclo:
    :ivar dFecIniC:
    :ivar dFecFinC:
    :ivar dVencPag:
    :ivar dContrato: Numero de contrato
    :ivar dSalAnt:
    :ivar dCodConDncp: Codigo de contratacion de la DNCP
    """

    class Meta:
        name = "tgGrupAdi"

    dCiclo: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 15,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dFecIniC: None | XmlDate = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": XmlDate(2018, 5, 1),
        },
    )
    dFecFinC: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        },
    )
    dVencPag: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_occurs": 3,
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        },
    )
    dContrato: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dSalAnt: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.9999"),
            "total_digits": 19,
            "fraction_digits": 4,
        },
    )
    dCodConDncp: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )


@dataclass(kw_only=True)
class TgGrupEner(CommonMixin):
    """
    Grupo del sector de energia electrica.

    :ivar dNroMed: Numero de medidor
    :ivar dActiv: Codigo de actividad
    :ivar dCateg: Codigo de categoría
    :ivar dLecAnt:
    :ivar dLecAct:
    :ivar dConKwh:
    """

    class Meta:
        name = "tgGrupEner"

    dNroMed: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 50,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dActiv: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 2,
        },
    )
    dCateg: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 3,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dLecAnt: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("99999999999.99"),
            "total_digits": 13,
            "fraction_digits": 2,
        },
    )
    dLecAct: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("99999999999.99"),
            "total_digits": 13,
            "fraction_digits": 2,
        },
    )
    dConKwh: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("99999999999.99"),
            "total_digits": 13,
            "fraction_digits": 2,
        },
    )


@dataclass(kw_only=True)
class TgGrupPolSeg(CommonMixin):
    """
    Póliza de seguros.

    :ivar dPoliza:
    :ivar dUnidVig: Descripción de la unidad de tiempo de vigencia
    :ivar dVigencia:
    :ivar dNumPoliza: Número de la póliza
    :ivar dFecIniVig:
    :ivar dFecFinVig:
    :ivar dCodInt: Código interno del ítem
    """

    class Meta:
        name = "tgGrupPolSeg"

    dPoliza: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        }
    )
    dUnidVig: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 15,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        }
    )
    dVigencia: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": Decimal("0"),
            "max_inclusive": Decimal("99999.9"),
            "total_digits": 6,
            "fraction_digits": 1,
        }
    )
    dNumPoliza: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 25,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        }
    )
    dFecIniVig: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d",
        },
    )
    dFecFinVig: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d",
        },
    )
    dCodInt: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 50,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )


@dataclass(kw_only=True)
class TgGrupSup(CommonMixin):
    """
    Grupo del sector de supermercados.

    :ivar dNomCaj: Nombre del cajero
    :ivar dEfectivo:
    :ivar dVuelto:
    :ivar dDonac:
    :ivar dDesDonac: Descripcion de la donacion
    """

    class Meta:
        name = "tgGrupSup"

    dNomCaj: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dEfectivo: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.9999"),
            "total_digits": 19,
            "fraction_digits": 4,
        },
    )
    dVuelto: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999.9999"),
            "total_digits": 10,
            "fraction_digits": 4,
        },
    )
    dDonac: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999.9999"),
            "total_digits": 10,
            "fraction_digits": 4,
        },
    )
    dDesDonac: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )


@dataclass(kw_only=True)
class TgOblAfe(CommonMixin):
    """
    Grupo de campos que identifican las obligaciones afectadas.
    """

    class Meta:
        name = "tgOblAfe"

    cOblAfe: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 3,
            "white_space": "collapse",
            "pattern": r"[1-9][0-9][0-9]",
        }
    )
    dDesOblAfe: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 21,
            "max_length": 65,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )


@dataclass(kw_only=True)
class TgPagCheq(CommonMixin):
    """
    Campos que describen el pago o entrega inicial de la operación con
    cheque.
    """

    class Meta:
        name = "tgPagCheq"

    dNumCheq: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 8,
            "max_length": 8,
            "pattern": r"[0-9]{8}",
        }
    )
    dBcoEmi: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 20,
            "white_space": "collapse",
        }
    )


class TgPagCredICondCred(Enum):
    VALUE_1 = 1
    VALUE_2 = 2


@dataclass(kw_only=True)
class TgRasMerc(CommonMixin):
    """
    Grupo de rastreo de la mercaderia.

    :ivar dNumLote:
    :ivar dVencMerc:
    :ivar dNSerie: Numero de serie
    :ivar dNumPedi: Numero de pedido
    :ivar dNumSegui: Numero de seguimiento del envio
    :ivar dNumReg:
    :ivar dNumRegEntCom:
    :ivar dNomPro: Nombre del Producto
    """

    class Meta:
        name = "tgRasMerc"

    dNumLote: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 80,
            "white_space": "preserve",
            "pattern": r".+",
        },
    )
    dVencMerc: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        },
    )
    dNSerie: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 10,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNumPedi: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNumSegui: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNumReg: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNumRegEntCom: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNomPro: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )


@dataclass(kw_only=True)
class TgTotSub(CommonMixin):
    """
    F.

    Campos que describen los subtotales y totales de la transacción
    documentada.
    """

    class Meta:
        name = "tgTotSub"

    dSubExe: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dSubExo: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dSub5: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dSub10: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dTotOpe: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dTotDesc: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dTotDescGlotem: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dTotAntItem: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dTotAnt: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dPorcDescTotal: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("100"),
            "total_digits": 11,
            "fraction_digits": 8,
        }
    )
    dDescTotal: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dAnticipo: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dRedon: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999.9999"),
            "total_digits": 8,
            "fraction_digits": 4,
        }
    )
    dComi: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dTotGralOpe: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dIVA5: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dIVA10: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dLiqTotIVA5: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dLiqTotIVA10: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dIVAComi: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dTotIVA: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dBaseGrav5: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dBaseGrav10: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dTBasGraIVA: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dTotalGs: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )


@dataclass(kw_only=True)
class TgValorRestaItem(CommonMixin):
    """
    Campos que describen los descuentos, anticipos y valor total por item.
    """

    class Meta:
        name = "tgValorRestaItem"

    dDescItem: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dPorcDesIt: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("100"),
            "total_digits": 11,
            "fraction_digits": 8,
        },
    )
    dDescGloItem: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dAntPreUniIt: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dAntGloPreUniIt: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )
    dTotOpeItem: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dTotOpeGs: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )


@dataclass(kw_only=True)
class TgVehTras(CommonMixin):
    """
    Campos que identifican el vehículo de traslado de mercaderías.

    :ivar dTiVehTras: Tipo de vehículo dentro de la clasificación
        mencionada en el campo "Modalidad del transporte"
    :ivar dMarVeh: Marca
    :ivar dTipIdenVeh: Tipo de identificación del vehículo
    :ivar dNroIDVeh: Número de identificación del vehículo
    :ivar dAdicVeh: Datos adicionales del vehículo
    :ivar dNroMatVeh: Número de matrícula del vehículo
    :ivar dNroVuelo: Tipo de vehiculo
    """

    class Meta:
        name = "tgVehTras"

    dTiVehTras: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 10,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dMarVeh: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 10,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dTipIdenVeh: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-2]",
        }
    )
    dNroIDVeh: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dAdicVeh: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNroMatVeh: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 7,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNroVuelo: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "length": 6,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )


@dataclass(kw_only=True)
class TgCopeDe(CommonMixin):
    """
    Campos de la operacion del Documento Electronico.
    """

    class Meta:
        name = "tgCOpeDE"

    iTipEmi: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[1-2]",
        }
    )
    dDesTipEmi: TdDesTipEmi = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dCodSeg: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": "1",
            "pattern": r"[0-9]{9}",
        }
    )
    dInfoEmi: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 3000,
            "white_space": "preserve",
            "pattern": r".+",
        },
    )
    dInfoFisc: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 3000,
            "white_space": "preserve",
            "pattern": r".+",
        },
    )


@dataclass(kw_only=True)
class TgCamAe(CommonMixin):
    """
    Campos que componen la Autofatura electrónica.
    """

    class Meta:
        name = "tgCamAE"

    iNatVen: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-2]",
        }
    )
    dDesNatVen: TdDesNatVen = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    iTipIDVen: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-4]",
        }
    )
    dDTipIDVen: TdDtipDoc = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dNumIDVen: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9A-Za-z\-]{1,20}",
        }
    )
    dNomVen: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dDirVen: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dNumCasVen: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 0,
            "total_digits": 6,
        }
    )
    cDepVen: TDepartamentos = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesDepVen: TDesDepartamento = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    cDisVen: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 4,
        },
    )
    dDesDisVen: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cCiuVen: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 5,
        }
    )
    dDesCiuVen: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dDirProv: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    cDepProv: TDepartamentos = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesDepProv: TDesDepartamento = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    cDisProv: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 4,
        },
    )
    dDesDisProv: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cCiuProv: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 5,
        }
    )
    dDesCiuProv: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )


@dataclass(kw_only=True)
class TgCamCarg(CommonMixin):
    """
    Campos generales de la carga.

    :ivar cUniMedTotVol:
    :ivar dDesUniMedTotVol:
    :ivar dTotVolMerc: Total volumen de la mercaderia
    :ivar cUniMedTotPes:
    :ivar dDesUniMedTotPes:
    :ivar dTotPesMerc: Total peso de la mercadería
    :ivar iCarCarga:
    :ivar dDesCarCarga:
    """

    class Meta:
        name = "tgCamCarg"

    cUniMedTotVol: None | TcUniMed = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesUniMedTotVol: None | TdDesUniMed = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dTotVolMerc: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 20,
        },
    )
    cUniMedTotPes: None | TcUniMed = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesUniMedTotPes: None | TdDesUniMed = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dTotPesMerc: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 20,
        },
    )
    iCarCarga: None | TgCamCargICarCarga = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesCarCarga: None | TgCamCargValue = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgCamDeasoc(CommonMixin):
    """
    Campos que identifican al documento asociado.

    :ivar iTipDocAso:
    :ivar dDesTipDocAso:
    :ivar dCdCDERef:
    :ivar dNTimDI:
    :ivar dEstDocAso:
    :ivar dPExpDocAso:
    :ivar dNumDocAso:
    :ivar iTipoDocAso:
    :ivar dDTipoDocAso:
    :ivar dFecEmiDI:
    :ivar dNumComRet: Numero de comprobante de retencion
    :ivar dNumResCF: Numero de resolucion de Credito Fiscal
    :ivar iTipCons:
    :ivar dDesTipCons:
    :ivar dNumCons: Numero de constancia
    :ivar dNumControl: Numero de control de la constancia
    :ivar dRucFus:
    :ivar dNumCuoDocAso:
    :ivar dImpCuoDocAso:
    """

    class Meta:
        name = "tgCamDEAsoc"

    iTipDocAso: TiTipDocAso = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesTipDocAso: TdDesTipDocAso = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dCdCDERef: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "length": 44,
            "pattern": r"[0-9]{2}([0-9]{7}[0-9A-D])[0-9]{34}",
        },
    )
    dNTimDI: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 8,
            "max_length": 8,
            "pattern": r"0+[1-9][0-9]*|[1-9]+[0-9]+",
        },
    )
    dEstDocAso: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "pattern": r"[0-9]{3}",
        },
    )
    dPExpDocAso: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "pattern": r"[0-9]{3}",
        },
    )
    dNumDocAso: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 7,
            "max_length": 7,
            "pattern": r"0+[1-9][0-9]*|[1-9]+[0-9]+",
        },
    )
    iTipoDocAso: None | TiTipoDoc = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDTipoDocAso: None | TdDesTipoDoc = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dFecEmiDI: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        },
    )
    dNumComRet: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "length": 15,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )
    dNumResCF: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "length": 15,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )
    iTipCons: None | TdTipCons = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesTipCons: None | TdDesTipCons = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dNumCons: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9]{11}",
        },
    )
    dNumControl: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "white_space": "preserve",
            "pattern": r"[0-9A-Za-z\-]{8}",
        },
    )
    dRucFus: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 8,
            "pattern": r"[1-9][0-9]*[0-9A-D]?",
        },
    )
    dNumCuoDocAso: None | object = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dImpCuoDocAso: None | object = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgCamEnt(CommonMixin):
    """
    Campos que identifican el local de entrega de las mercaderías.
    """

    class Meta:
        name = "tgCamEnt"

    dDirLocEnt: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dNumCasEnt: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 0,
            "total_digits": 6,
        }
    )
    dComp1Ent: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dComp2Ent: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cDepEnt: TDepartamentos = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesDepEnt: TDesDepartamento = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    cDisEnt: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 4,
        },
    )
    dDesDisEnt: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cCiuEnt: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 5,
        }
    )
    dDesCiuEnt: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dTelEnt: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 6,
            "max_length": 15,
            "pattern": r".+",
        },
    )


@dataclass(kw_only=True)
class TgCamFe(CommonMixin):
    """
    Campos que componen la factura electronica.
    """

    class Meta:
        name = "tgCamFE"

    iIndPres: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-6]|9",
        }
    )
    dDesIndPres: str | TdDesIndPresValue = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "preserve",
            "pattern": r".+",
        }
    )
    dFecEmNR: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        },
    )
    gCompPub: None | TgCompPub = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgCamFee(CommonMixin):
    """
    Campos que componen la factura electronica de exportacion.

    :ivar cFleExp:
    :ivar dDesFleExp:
    :ivar dPuEmb: Puerto de embarque
    """

    class Meta:
        name = "tgCamFEE"

    cFleExp: PaisType = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesFleExp: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 50,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dPuEmb: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 5,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )


@dataclass(kw_only=True)
class TgCamFei(CommonMixin):
    """
    Campos que componen la factura electronica de importacion FEI.
    """

    class Meta:
        name = "tgCamFEI"

    cTipRegImp: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9]{4}",
        }
    )
    dPuLleg: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 5,
            "max_length": 50,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dNuDesp: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 16,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dFecDesp: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        }
    )
    dNomDesp: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dRucDesp: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 8,
            "pattern": r"[1-9][0-9]*[0-9A-D]?",
        }
    )
    dDVDesp: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[0-9]",
        }
    )
    cPaisProd: PaisType = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesPaisProd: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 50,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dVend: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dValorInv: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 12,
            "fraction_digits": 4,
        }
    )
    dValorFle: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 10,
            "fraction_digits": 4,
        }
    )
    dValorSeg: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999"),
            "total_digits": 10,
            "fraction_digits": 4,
        }
    )
    dValorImpGs: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": 0,
            "max_inclusive": 9999999999,
        }
    )
    dDerAdu: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": Decimal("0"),
            "max_inclusive": Decimal("99999999.9999"),
            "total_digits": 12,
            "fraction_digits": 4,
        }
    )
    dIndi: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": Decimal("0"),
            "max_inclusive": Decimal("99999999.9999"),
            "total_digits": 12,
            "fraction_digits": 4,
        }
    )
    dSerValor: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": Decimal("0"),
            "max_inclusive": Decimal("99999999.9999"),
            "total_digits": 12,
            "fraction_digits": 4,
        }
    )
    dIVAImp: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": Decimal("0"),
            "max_inclusive": Decimal("99999999.9999"),
            "total_digits": 12,
            "fraction_digits": 4,
        }
    )
    dTasaIntAd: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 1,
            "max_inclusive": 99,
        }
    )


@dataclass(kw_only=True)
class TgCamIsc(CommonMixin):
    """
    Campos que describen el ISC de la operacion por ítem.
    """

    class Meta:
        name = "tgCamISC"

    cCatISC: TcCatIsc = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesCatISC: TdDesCatIsc = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    cTasaISC: TcTasaIsc = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dBaseGravISC: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dLiqISCItem: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )


@dataclass(kw_only=True)
class TgCamIva(CommonMixin):
    """
    Campos que describen el IVA de la operación por ítem.
    """

    class Meta:
        name = "tgCamIVA"

    iAfecIVA: TiAfecIva = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesAfecIVA: TdDesAfecIva = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dPropIVA: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("100"),
            "total_digits": 11,
            "fraction_digits": 8,
        }
    )
    dTasaIVA: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 0,
            "total_digits": 2,
        }
    )
    dBasGravIVA: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dLiqIVAItem: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dBasExe: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )


@dataclass(kw_only=True)
class TgCamNcde(CommonMixin):
    """
    Campos que componen la Nota de credito/Debito Electronica.
    """

    class Meta:
        name = "tgCamNCDE"

    iMotEmi: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "white_space": "preserve",
            "pattern": r"[1-8]",
        }
    )
    dDesMotEmi: TdDesMotEmi = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )


@dataclass(kw_only=True)
class TgCamNre(CommonMixin):
    """
    Campos que componen la nora de remision electronica.

    :ivar iMotEmiNR:
    :ivar dDesMotEmiNR:
    :ivar iRespEmiNR:
    :ivar dDesRespEmiNR:
    :ivar dKmR: Kilometros estimados de recorrido
    :ivar dFecEm:
    :ivar cPreFle:
    """

    class Meta:
        name = "tgCamNRE"

    iMotEmiNR: TiMotivTras = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesMotEmiNR: str | TdDmotivTrasValue = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    iRespEmiNR: TiRespEmiNr = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesRespEmiNR: TdDesRespEmiNr = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dKmR: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 1,
            "max_inclusive": 99999,
        }
    )
    dFecEm: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        },
    )
    cPreFle: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        },
    )


@dataclass(kw_only=True)
class TgCamRde(CommonMixin):
    """
    Campos que componen el Recibo de Dinero Electrónico.

    :ivar iForPag:
    :ivar dDesForPag:
    :ivar dNumTrans: Número de Transacción
    :ivar dConc: Concepto/Observación
    :ivar dRucEntFin:
    :ivar dDvEntFin:
    :ivar dNomEntFin: Nombre o Razón Social de la Entidad Financiera
    :ivar dImpPag:
    """

    class Meta:
        name = "tgCamRDE"

    iForPag: TiForPag = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesForPag: str | TdDesForPagValue = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "preserve",
            "pattern": r".+",
        }
    )
    dNumTrans: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 10,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )
    dConc: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        }
    )
    dRucEntFin: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 8,
            "pattern": r"[1-9][0-9]*[0-9A-D]?",
        },
    )
    dDvEntFin: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[0-9]",
        },
    )
    dNomEntFin: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 255,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )
    dImpPag: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.9999"),
            "total_digits": 19,
            "fraction_digits": 4,
        }
    )


@dataclass(kw_only=True)
class TgCamSal(CommonMixin):
    """
    Campos que identifican el local de salida de las mercaderías.
    """

    class Meta:
        name = "tgCamSal"

    dDirLocSal: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dNumCasSal: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 0,
            "total_digits": 6,
        }
    )
    dComp1Sal: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dComp2Sal: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cDepSal: TDepartamentos = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesDepSal: TDesDepartamento = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    cDisSal: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 4,
        },
    )
    dDesDisSal: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cCiuSal: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 5,
        }
    )
    dDesCiuSal: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dTelSal: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 6,
            "max_length": 15,
            "pattern": r".+",
        },
    )


@dataclass(kw_only=True)
class TgCamTrans(CommonMixin):
    """
    Campos que identifican al transportista (persona física o jurídica).
    """

    class Meta:
        name = "tgCamTrans"

    iNatTrans: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-2]",
        }
    )
    dNomTrans: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dRucTrans: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 8,
            "pattern": r"[1-9][0-9]*[0-9A-D]?",
        },
    )
    dDVTrans: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[0-9]",
        },
    )
    iTipIDTrans: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-4]",
        },
    )
    dDTipIDTrans: None | TdDtipDoc = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dNumIDTrans: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9A-Za-z\-]{1,20}",
        },
    )
    cNacTrans: None | PaisType = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesNacTrans: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 50,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNumIDChof: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9A-Za-z\-]{1,20}",
        }
    )
    dNomChof: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dDomFisc: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 150,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dDirChof: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dNombAg: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dRucAg: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 8,
            "pattern": r"[1-9][0-9]*[0-9A-D]?",
        },
    )
    dDVAg: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[0-9]",
        },
    )
    dDirAge: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )


@dataclass(kw_only=True)
class TgCuotas(CommonMixin):
    """
    Campos que describen las cuotas.
    """

    class Meta:
        name = "tgCuotas"

    cMoneCuo: CMondT = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDMoneCuo: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 20,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        }
    )
    dMonCuota: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.9999"),
            "total_digits": 19,
            "fraction_digits": 4,
        }
    )
    dVencCuo: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        },
    )


@dataclass(kw_only=True)
class TgDtim(CommonMixin):
    """
    Campos de datos del timbrado.
    """

    class Meta:
        name = "tgDTim"

    iTiDE: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"1|[4-7]|9|10",
        }
    )
    dDesTiDE: TdDesTiDe = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dNumTim: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 8,
            "max_length": 8,
            "pattern": r"0+[1-9][0-9]*|[1-9]+[0-9]+",
        }
    )
    dEst: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "pattern": r"[0-9]{3}",
        }
    )
    dPunExp: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "pattern": r"[0-9]{3}",
        }
    )
    dNumDoc: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 7,
            "max_length": 7,
            "pattern": r"0+[1-9][0-9]*|[1-9]+[0-9]+",
        }
    )
    dSerieNum: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "white_space": "preserve",
            "pattern": r"[A-Z]{2}",
        },
    )
    dFeIniT: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": "2018-05-01",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        }
    )


@dataclass(kw_only=True)
class TgDatRec(CommonMixin):
    """
    Campos que identifican al receptor del Documento Electrónico DE.

    :ivar iNatRec:
    :ivar iTiOpe:
    :ivar cPaisRec:
    :ivar dDesPaisRe:
    :ivar iTiContRec:
    :ivar dRucRec:
    :ivar dDVRec:
    :ivar iTipIDRec:
    :ivar dDTipIDRec:
    :ivar dNumIDRec:
    :ivar dNomRec:
    :ivar dNomFanRec:
    :ivar dDirRec:
    :ivar dNumCasRec:
    :ivar cDepRec:
    :ivar dDesDepRec:
    :ivar cDisRec:
    :ivar dDesDisRec:
    :ivar cCiuRec:
    :ivar dDesCiuRec:
    :ivar dTelRec:
    :ivar dCelRec:
    :ivar dEmailRec:
    :ivar dCodCliente: Codigo del Cliente
    """

    class Meta:
        name = "tgDatRec"

    iNatRec: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-2]",
        }
    )
    iTiOpe: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-4]",
        }
    )
    cPaisRec: PaisType = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesPaisRe: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 50,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    iTiContRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-2]",
        },
    )
    dRucRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 8,
            "pattern": r"[1-9][0-9]*[0-9A-D]?",
        },
    )
    dDVRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[0-9]",
        },
    )
    iTipIDRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-6]|9",
        },
    )
    dDTipIDRec: None | str | TdDtipDocRecValue = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "preserve",
            "pattern": r".+",
        },
    )
    dNumIDRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9A-Za-z\-]{1,20}",
        },
    )
    dNomRec: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dNomFanRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dDirRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNumCasRec: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 0,
            "total_digits": 6,
        },
    )
    cDepRec: None | TDepartamentos = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesDepRec: None | TDesDepartamento = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    cDisRec: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 4,
        },
    )
    dDesDisRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cCiuRec: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 5,
        },
    )
    dDesCiuRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dTelRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 6,
            "max_length": 15,
            "pattern": r".+",
        },
    )
    dCelRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 10,
            "max_length": 20,
            "pattern": r".+",
        },
    )
    dEmailRec: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"([0-9a-zA-Z]([0-9a-zA-Z\.\-_])*@([0-9a-zA-Z][0-9a-zA-Z\-_]*\.)+[a-zA-Z]{2,9})",
        },
    )
    dCodCliente: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 15,
            "white_space": "collapse",
        },
    )


@dataclass(kw_only=True)
class TgGrupSeg(CommonMixin):
    """
    Datos del sector de seguros.

    :ivar dCodEmpSeg: Codigo de la empresa de seguros en la
        Superintedencia Nacional de Seguros
    :ivar gGrupPolSeg:
    """

    class Meta:
        name = "tgGrupSeg"

    dCodEmpSeg: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 20,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )
    gGrupPolSeg: list[TgGrupPolSeg] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_occurs": 1,
            "max_occurs": 999,
        },
    )


@dataclass(kw_only=True)
class TgOpeCom(CommonMixin):
    """
    Campos inherentes a la operacion comercial.
    """

    class Meta:
        name = "tgOpeCom"

    iTipTra: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 1,
            "max_inclusive": 13,
        },
    )
    dDesTipTra: None | TdDesTiTran = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    iTImp: TiTimp = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesTImp: TdDesTimp = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    cMoneOpe: CMondT = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesMoneOpe: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 20,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        }
    )
    dCondTiCam: None | TdCondTiCam = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dTiCam: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": Decimal("0"),
            "max_exclusive": Decimal("99999.9999"),
            "total_digits": 9,
            "fraction_digits": 4,
        },
    )
    iCondAnt: None | TiCondAnt = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesCondAnt: None | TdDesCondAnt = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gOblAfe: list[TgOblAfe] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_occurs": 12,
        },
    )


@dataclass(kw_only=True)
class TgPagTarCd(CommonMixin):
    """
    Campos que describen el pago o entrega inicial de la operación con
    tarjeta de crédito/débito.

    :ivar iDenTarj:
    :ivar dDesDenTarj:
    :ivar dRSProTar:
    :ivar dRUCProTar:
    :ivar dDVProTar:
    :ivar iForProPa:
    :ivar dCodAuOpe:
    :ivar dNomTit: Nombre del titular de la tarjeta
    :ivar dNumTarj: Numero de la tarjeta
    """

    class Meta:
        name = "tgPagTarCD"

    iDenTarj: TiDenTarj = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesDenTarj: str | TdDesDenTarjValue = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "preserve",
            "pattern": r".+",
        }
    )
    dRSProTar: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dRUCProTar: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 8,
            "pattern": r"[1-9][0-9]*[0-9A-D]?",
        },
    )
    dDVProTar: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[0-9]",
        },
    )
    iForProPa: TiForProPa = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dCodAuOpe: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 100000,
            "total_digits": 10,
        },
    )
    dNomTit: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNumTarj: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 4,
        },
    )


@dataclass(kw_only=True)
class TgRespDe(CommonMixin):
    """
    Grupo de Campos que identifican al responsable de la generación del DE.
    """

    class Meta:
        name = "tgRespDE"

    iTipIDRespDE: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-4]|9",
        }
    )
    dDTipIDRespDE: str | TdDtipIdrespDeValue = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "preserve",
            "pattern": r".+",
        }
    )
    dNumIDRespDE: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9A-Za-z\-]{1,20}",
        }
    )
    dNomRespDE: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dCarRespDE: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 100,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )


@dataclass(kw_only=True)
class TgValorItem(CommonMixin):
    """
    Campos que describen el precio, tipo de cambio y valor total de la
    operación por ítem.
    """

    class Meta:
        name = "tgValorItem"

    dPUniProSer: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    dTiCamIt: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": Decimal("0"),
            "max_exclusive": Decimal("99999.9999"),
            "total_digits": 9,
            "fraction_digits": 4,
        },
    )
    dTotBruOpeItem: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.99999999"),
            "total_digits": 23,
            "fraction_digits": 8,
        }
    )
    gValorRestaItem: TgValorRestaItem = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )


@dataclass(kw_only=True)
class TgVehNuevo(CommonMixin):
    """
    Sector de automotores nuevos y usados.

    :ivar iTipOpVN:
    :ivar dDesTipOpVN:
    :ivar dChasis:
    :ivar dColor:
    :ivar dPotencia: Potencia del motor (CV)
    :ivar dCapMot: Capacidad del motor (cc)
    :ivar dPNet:
    :ivar dPBruto:
    :ivar iTipCom:
    :ivar dDesTipCom:
    :ivar dNroMotor: Numero de motor
    :ivar dCapTracc:
    :ivar dAnoFab: Anho de fabricacion
    :ivar cTipVeh:
    :ivar dCapac: Capacidad máxima de pasajeros
    :ivar dCilin: Cilindradas del motor
    """

    class Meta:
        name = "tgVehNuevo"

    iTipOpVN: None | TiTipOpVn = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesTipOpVN: None | TdDesTipOpVn = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dChasis: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9A-Za-z]{17}",
        },
    )
    dColor: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 10,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dPotencia: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 4,
        },
    )
    dCapMot: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 4,
        },
    )
    dPNet: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999.9999"),
            "total_digits": 10,
            "fraction_digits": 4,
        },
    )
    dPBruto: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999.9999"),
            "total_digits": 10,
            "fraction_digits": 4,
        },
    )
    iTipCom: None | TiTipCom = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesTipCom: None | str | TdDesTipComValue = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "preserve",
            "pattern": r".+",
        },
    )
    dNroMotor: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 21,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dCapTracc: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999.9999"),
            "total_digits": 10,
            "fraction_digits": 4,
        },
    )
    dAnoFab: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[1-9][0-9]{3}",
        },
    )
    cTipVeh: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 10,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dCapac: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 3,
        },
    )
    dCilin: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"/d",
        },
    )


@dataclass(kw_only=True)
class TgCamEsp(CommonMixin):
    """
    Campos complementarios comerciales de uso especifico.
    """

    class Meta:
        name = "tgCamEsp"

    gGrupEner: list[TgGrupEner] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_occurs": 9,
        },
    )
    gGrupSeg: None | TgGrupSeg = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gGrupSup: None | TgGrupSup = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gGrupAdi: None | TgGrupAdi = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgCamGen(CommonMixin):
    """
    Campos complementarios comerciales de uso general.

    :ivar dOrdCompra: Numero de orden de compra
    :ivar dOrdVta: Numero de orden de venta
    :ivar dAsiento: Número de asiento contable
    :ivar gCamCarg:
    """

    class Meta:
        name = "tgCamGen"

    dOrdCompra: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 15,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )
    dOrdVta: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 15,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )
    dAsiento: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 10,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        },
    )
    gCamCarg: None | TgCamCarg = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgCamItem(CommonMixin):
    """
    Campos que describen los items de la operacion.
    """

    class Meta:
        name = "tgCamItem"

    dCodInt: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 50,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dParAranc: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9]{4}",
        },
    )
    dNCM: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9]{6,8}",
        },
    )
    dDncpG: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9]{8}",
        },
    )
    dDncpE: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9]{3,4}",
        },
    )
    dGtin: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9]{8,14}",
        },
    )
    dGtinPq: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[0-9]{8,14}",
        },
    )
    dDesProSer: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 2000,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    cUniMed: TcUniMed = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesUniMed: TdDesUniMed = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dCantProSer: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999.99999999"),
            "total_digits": 18,
            "fraction_digits": 8,
        }
    )
    cPaisOrig: None | PaisType = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesPaisOrig: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 50,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dInfItem: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 500,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cRelMerc: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-2]",
        },
    )
    dDesRelMerc: None | TdDesRelMerc = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dCanQuiMer: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999.9999"),
            "total_digits": 14,
            "fraction_digits": 4,
        },
    )
    dPorQuiMer: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("100"),
            "total_digits": 11,
            "fraction_digits": 8,
        },
    )
    dCDCAnticipo: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "length": 44,
            "pattern": r"[0-9]{2}([0-9]{7}[0-9A-D])[0-9]{34}",
        },
    )
    gValorItem: None | TgValorItem = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamIVA: None | TgCamIva = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gRasMerc: None | TgRasMerc = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gVehNuevo: None | TgVehNuevo = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgEmis(CommonMixin):
    """
    Campos que identifican al emisor del Documento Electrónico DE.

    :ivar dRucEm:
    :ivar dDVEmi:
    :ivar iTipCont:
    :ivar cTipReg:
    :ivar dNomEmi:
    :ivar dNomFanEmi:
    :ivar dDirEmi:
    :ivar dNumCas:
    :ivar dCompDir1:
    :ivar dCompDir2:
    :ivar cDepEmi:
    :ivar dDesDepEmi:
    :ivar cDisEmi:
    :ivar dDesDisEmi:
    :ivar cCiuEmi:
    :ivar dDesCiuEmi:
    :ivar dTelEmi:
    :ivar dEmailE:
    :ivar dDenSuc: Denominación comercial de la sucursal
    :ivar gActEco:
    :ivar gRespDE:
    """

    class Meta:
        name = "tgEmis"

    dRucEm: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 8,
            "pattern": r"[1-9][0-9]*[0-9A-D]?",
        }
    )
    dDVEmi: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[0-9]",
        }
    )
    iTipCont: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[1-2]",
        }
    )
    cTipReg: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[1-8]",
        },
    )
    dNomEmi: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dNomFanEmi: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dDirEmi: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dNumCas: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": 0,
            "total_digits": 6,
        }
    )
    dCompDir1: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dCompDir2: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 255,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cDepEmi: TDepartamentos = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesDepEmi: TDesDepartamento = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    cDisEmi: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": "1",
            "pattern": r"[0-9]{1,4}",
        },
    )
    dDesDisEmi: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    cCiuEmi: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": "1",
            "max_inclusive": "99999",
            "pattern": r"[0-9]{1,5}",
        }
    )
    dDesCiuEmi: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        }
    )
    dTelEmi: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 6,
            "max_length": 15,
            "pattern": r".+",
        }
    )
    dEmailE: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"([0-9a-zA-Z]([0-9a-zA-Z\.\-_])*@([0-9a-zA-Z][0-9a-zA-Z\-_]*\.)+[a-zA-Z]{2,9})",
        }
    )
    dDenSuc: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 30,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    gActEco: list[TgActEco] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_occurs": 1,
            "max_occurs": 9,
        },
    )
    gRespDE: None | TgRespDe = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgPagCont(CommonMixin):
    """
    Campos que describen la forma de pago al contado.
    """

    class Meta:
        name = "tgPagCont"

    iTiPago: TiTiPago = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesTiPag: str | TdDesTiPagValue = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "preserve",
            "pattern": r".+",
        }
    )
    dMonTiPag: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.9999"),
            "total_digits": 19,
            "fraction_digits": 4,
        }
    )
    cMoneTiPag: CMondT = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDMoneTiPag: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 3,
            "max_length": 20,
            "white_space": "collapse",
            "pattern": r".*[^\s].*",
        }
    )
    dTiCamTiPag: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_exclusive": Decimal("0"),
            "max_exclusive": Decimal("99999.9999"),
            "total_digits": 9,
            "fraction_digits": 4,
        },
    )
    gPagTarCD: None | TgPagTarCd = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gPagCheq: None | TgPagCheq = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgPagCred(CommonMixin):
    """
    Campos que describen la operación a crédito.

    :ivar iCondCred: Condicion de la operacion de credito
    :ivar dDCondCred:
    :ivar dPlazoCre: Plazo del crédito
    :ivar dCuotas: Cantidad de cuotas
    :ivar dMonEnt:
    :ivar gCuotas:
    """

    class Meta:
        name = "tgPagCred"

    iCondCred: TgPagCredICondCred = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 1,
        }
    )
    dDCondCred: TdDcondCred = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dPlazoCre: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 2,
            "max_length": 15,
            "white_space": "collapse",
        },
    )
    dCuotas: None | int = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "total_digits": 3,
        },
    )
    dMonEnt: None | Decimal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("999999999999999.9999"),
            "total_digits": 19,
            "fraction_digits": 4,
        },
    )
    gCuotas: list[TgCuotas] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_occurs": 999,
        },
    )


@dataclass(kw_only=True)
class TgTransp(CommonMixin):
    """
    Campos que describen el transporte de mercaderias.

    :ivar iTipTrans:
    :ivar dDesTipTrans:
    :ivar iModTrans:
    :ivar dDesModTrans:
    :ivar iRespFlete:
    :ivar cCondNeg:
    :ivar dNuManif: Número de manifiesto o conocimiento de carga/
        declaración de tránsito aduanero/ Carta de porte internacional
    :ivar dNuDespImp: Numero de despacho de importación
    :ivar dIniTras:
    :ivar dFinTras:
    :ivar cPaisDest:
    :ivar dDesPaisDest:
    :ivar gCamSal:
    :ivar gCamEnt:
    :ivar gVehTras:
    :ivar gCamTrans:
    """

    class Meta:
        name = "tgTransp"

    iTipTrans: None | TiTtrans = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesTipTrans: None | TdDesTtrans = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    iModTrans: TiModTrans = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDesModTrans: TdDesModTrans = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    iRespFlete: TiRespFlete = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    cCondNeg: None | TcCondNeg = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dNuManif: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "max_length": 15,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dNuDespImp: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 1,
            "length": 16,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    dIniTras: None | XmlDate = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_inclusive": XmlDate(2018, 5, 1),
        },
    )
    dFinTras: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[2-9][0-9]{3}-([0][1-9]|[1][0-2])-([0][0-9]|[1-2][0-9]|[3][0-1])",
        },
    )
    cPaisDest: None | PaisType = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    dDesPaisDest: None | str = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_length": 4,
            "max_length": 50,
            "white_space": "preserve",
            "pattern": r".*[^\s].*",
        },
    )
    gCamSal: None | TgCamSal = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamEnt: list[TgCamEnt] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_occurs": 99,
        },
    )
    gVehTras: list[TgVehTras] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_occurs": 4,
        },
    )
    gCamTrans: None | TgCamTrans = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgCamCond(CommonMixin):
    """
    Campos que describen la condición de la operación.
    """

    class Meta:
        name = "tgCamCond"

    iCondOpe: TiCondOpe = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    dDCondOpe: TdDcondOpe = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    gPaConEIni: list[TgPagCont] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_occurs": 999,
        },
    )
    gPagCred: None | TgPagCred = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )


@dataclass(kw_only=True)
class TgDaGoc(CommonMixin):
    """
    Campos Generales del Documento Electrónico DE.
    """

    class Meta:
        name = "tgDaGOC"

    dFeEmiDE: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d",
        }
    )
    gOpeCom: None | TgOpeCom = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gEmis: TgEmis = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    gDatRec: TgDatRec = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )


@dataclass(kw_only=True)
class TgDtipDe(CommonMixin):
    """
    Campos específicos por tipo de documento electronico.
    """

    class Meta:
        name = "tgDtipDE"

    gCamFE: None | TgCamFe = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamAE: None | TgCamAe = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamNCDE: None | TgCamNcde = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamNRE: None | TgCamNre = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamCond: None | TgCamCond = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamItem: list[TgCamItem] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "min_occurs": 1,
            "max_occurs": 999,
        },
    )
    gCamEsp: None | TgCamEsp = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gTransp: None | TgTransp = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamRDE: list[TgCamRde] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_occurs": 999,
        },
    )


@dataclass(kw_only=True)
class TDe(CommonMixin):
    """
    Campos firmados del DE.

    :ivar dDVId:
    :ivar dFecFirma:
    :ivar dSisFact: 1-Sistema de facturación del contribuyente
    :ivar gOpeDE:
    :ivar gTimb:
    :ivar gDatGralOpe:
    :ivar gDtipDE:
    :ivar gTotSub:
    :ivar gCamGen:
    :ivar gCamDEAsoc:
    :ivar Id:
    """

    class Meta:
        name = "tDE"

    dDVId: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "white_space": "collapse",
            "pattern": r"[0-9]",
        }
    )
    dFecFirma: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d",
        }
    )
    dSisFact: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_inclusive": 1,
        }
    )
    gOpeDE: TgCopeDe = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    gTimb: TgDtim = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    gDatGralOpe: TgDaGoc = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    gDtipDE: TgDtipDe = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    gTotSub: None | TgTotSub = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamGen: None | TgCamGen = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        },
    )
    gCamDEAsoc: list[TgCamDeasoc] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "max_occurs": 99,
        },
    )
    Id: str = field(
        metadata={
            "type": "Attribute",
            "length": 44,
            "pattern": r"[0-9]{2}([0-9]{7}[0-9A-D])[0-9]{34}",
        }
    )


@dataclass(kw_only=True)
class RDe(CommonMixin):
    """
    :ivar dVerFor:
    :ivar DE:
    :ivar Signature: Firma Digital del DE
    :ivar gCamFuFD:
    """

    class Meta:
        name = "rDE"

    dVerFor: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
            "pattern": r"[1][5][0]",
        }
    )
    DE: TDe = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
    Signature: Signature = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2000/09/xmldsig#",
        }
    )
    gCamFuFD: TgCamFuFd = field(
        metadata={
            "type": "Element",
            "namespace": "http://ekuatia.set.gov.py/sifen/xsd",
        }
    )
