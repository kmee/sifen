from __future__ import annotations

from enum import Enum

__NAMESPACE__ = "http://ekuatia.set.gov.py/sifen/xsd"


class TcCatIsc(Enum):
    """
    Categoria de ISC.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5


class TcCondNeg(Enum):
    """
    Condicion de la negociacion.

    :cvar CFR: Costo y flete
    :cvar CIF: Costo, seguro y flete
    :cvar CIP: Transporte y seguros pagados hasta
    :cvar CPT: Transporte pagado hasta
    :cvar DAP: Entregada en el lugar convenido
    :cvar DAT: Entregada en terminal
    :cvar DDP: Entregada derechos pagados
    :cvar EXW: En fabrica
    :cvar FAS: Franco al costado del buque
    :cvar FCA: Franco transportista
    :cvar FOB: Franco a bordo
    """

    CFR = "CFR"
    CIF = "CIF"
    CIP = "CIP"
    CPT = "CPT"
    DAP = "DAP"
    DAT = "DAT"
    DDP = "DDP"
    EXW = "EXW"
    FAS = "FAS"
    FCA = "FCA"
    FOB = "FOB"


class TcTasaIsc(Enum):
    """
    Tasa del ISC.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5
    VALUE_6 = 6
    VALUE_7 = 7
    VALUE_8 = 8
    VALUE_9 = 9
    VALUE_10 = 10
    VALUE_11 = 11
    VALUE_12 = 12


class TdCondTiCam(Enum):
    """
    Condición del tipo de cambio 1(Global), 2(Por ítem).
    """

    VALUE_1 = 1
    VALUE_2 = 2


class TdDcondCred(Enum):
    """
    Descripción de la condición de la operación a crédito.
    """

    PLAZO = "Plazo"
    CUOTA = "Cuota"


class TdDcondOpe(Enum):
    """
    Descripcion de condicion de operacion.
    """

    CONTADO = "Contado"
    CR_DITO = "Crédito"


class TdDmotivTrasValue(Enum):
    TRASLADO_POR_VENTAS = "Traslado por ventas"
    TRASLADO_POR_CONSIGNACI_N = "Traslado por consignación"
    EXPORTACI_N = "Exportación"
    TRASLADO_POR_COMPRA = "Traslado por compra"
    IMPORTACI_N = "Importación"
    TRASLADO_POR_DEVOLUCI_N = "Traslado por devolución"
    TRASLADO_ENTRE_LOCALES_DE_LA_EMPRESA = (
        "Traslado entre locales de la empresa"
    )
    TRASLADO_DE_BIENES_POR_TRANSFORMACI_N = (
        "Traslado de bienes por transformación"
    )
    TRASLADO_DE_BIENES_PARA_REPARACI_N = "Traslado de bienes para reparación"
    TRASLADO_POR_EMISOR_M_VIL = "Traslado por emisor móvil"
    EXHIBICI_N_O_DEMOSTRACI_N = "Exhibición o Demostración"
    PARTICIPACI_N_EN_FERIAS = "Participación en ferias"
    TRASLADO_DE_ENCOMIENDA = "Traslado de encomienda"
    DECOMISO = "Decomiso"


class TdDtipIdrespDeValue(Enum):
    C_DULA_PARAGUAYA = "Cédula paraguaya"
    PASAPORTE = "Pasaporte"
    C_DULA_EXTRANJERA = "Cédula extranjera"
    CARNET_DE_RESIDENCIA = "Carnet de residencia"


class TdDesAfecIva(Enum):
    """
    Descripcion de la afectacion del IVA.
    """

    GRAVADO_IVA = "Gravado IVA"
    EXONERADO_ART_100_LEY_6380_2019 = "Exonerado (Art. 100 - Ley 6380/2019)"
    EXENTO = "Exento"
    GRAVADO_PARCIAL_GRAV_EXENTO = "Gravado parcial (Grav- Exento)"


class TdDesCatIsc(Enum):
    """
    Descripcion de categoria de ISC.
    """

    SECCION_I_CIGARRILLOS_TABACOS_ESENCIAS_Y_OTROS_DERIVADOS_DEL_TABACO = (
        "SECCION I-(Cigarrillos,Tabacos,Esencias y Otros derivados del Tabaco)"
    )
    SECCION_II_BEBIDAS_CON_Y_SIN_ALCOHOL = (
        "SECCION II - (Bebidas con y sin alcohol)"
    )
    SECCION_III_ALCOHOLES_Y_DERIVADOS_DEL_ALCOHOL = (
        "SECCION III - (Alcoholes y Derivados del alcohol)"
    )
    SECCION_IV_COMBUSTIBLES = "SECCION IV - (Combustibles)"
    SECCION_V_ART_CULOS_CONSIDERADOS_DE_LUJO = (
        "SECCION V - (Artículos considerados de lujo)"
    )


class TdDesCondAnt(Enum):
    """
    Descripción de la condición del Anticipo.

    :cvar ANTICIPO_GLOBAL: Corresponde al codigo 1 del campo iCondAnt
    :cvar ANTICIPO_POR_TEM: Corresponde al codigo 2 del campo iCondAnt
    """

    ANTICIPO_GLOBAL = "Anticipo Global"
    ANTICIPO_POR_TEM = "Anticipo por Ítem"


class TdDesDenTarjValue(Enum):
    VISA = "Visa"
    MASTERCARD = "Mastercard"
    AMERICAN_EXPRESS = "American Express"
    MAESTRO = "Maestro"
    PANAL = "Panal"
    CABAL = "Cabal"


class TdDesForPagValue(Enum):
    EFECTIVO = "Efectivo"
    TRANSFERENCIA_BANCARIA = "Transferencia bancaria"


class TdDesIndPresValue(Enum):
    OPERACI_N_PRESENCIAL = "Operación presencial"
    OPERACI_N_ELECTR_NICA = "Operación electrónica"
    OPERACI_N_TELEMARKETING = "Operación telemarketing"
    VENTA_A_DOMICILIO = "Venta a domicilio"
    OPERACI_N_BANCARIA = "Operación bancaria"
    OPERACI_N_C_CLICA = "Operación cíclica"


class TdDesModTrans(Enum):
    """
    Descripcion de la Modalidad de transporte.
    """

    TERRESTRE = "Terrestre"
    FLUVIAL = "Fluvial"
    A_REO = "Aéreo"
    MULTIMODAL = "Multimodal"


class TdDesMotEmi(Enum):
    """
    Descripcion del motivo de la emision de la nota de credito/debito.
    """

    DEVOLUCI_N_Y_AJUSTE_DE_PRECIOS = "Devolución y Ajuste de precios"
    DEVOLUCI_N = "Devolución"
    DESCUENTO = "Descuento"
    BONIFICACI_N = "Bonificación"
    CR_DITO_INCOBRABLE = "Crédito incobrable"
    RECUPERO_DE_COSTO = "Recupero de costo"
    RECUPERO_DE_GASTO = "Recupero de gasto"
    AJUSTE_DE_PRECIO = "Ajuste de precio"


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


class TdDesTimp(Enum):
    """
    Descripción del tipo de impuesto afectado.

    :cvar IVA: Corresponde al codigo 1 del campo dDesTimp
    :cvar ISC: Corresponde al codigo 2 del campo dDesTimp
    :cvar RENTA: Corresponde al codigo 3 del campo dDesTimp
    :cvar NINGUNO: Corresponde al codigo 4 del campo dDesTimp
    :cvar IVA_RENTA: Corresponde al codigo 5 del campo dDesTimp
    """

    IVA = "IVA"
    ISC = "ISC"
    RENTA = "Renta"
    NINGUNO = "Ninguno"
    IVA_RENTA = "IVA - Renta"


class TdDesTipoDoc(Enum):
    """
    Tipos de documentos impresos.
    """

    FACTURA = "Factura"
    NOTA_DE_CR_DITO = "Nota de crédito"
    NOTA_DE_D_BITO = "Nota de débito"
    NOTA_DE_REMISI_N = "Nota de remisión"


class TdDesTtrans(Enum):
    """
    Descripcion del tipo de transporte.
    """

    PROPIO = "Propio"
    TERCERO = "Tercero"


class TdDesTiDe(Enum):
    """
    Descripcion del tipo de documento electronico.
    """

    FACTURA_ELECTR_NICA = "Factura electrónica"
    AUTOFACTURA_ELECTR_NICA = "Autofactura electrónica"
    NOTA_DE_CR_DITO_ELECTR_NICA = "Nota de crédito electrónica"
    NOTA_DE_D_BITO_ELECTR_NICA = "Nota de débito electrónica"
    NOTA_DE_REMISI_N_ELECTR_NICA = "Nota de remisión electrónica"
    BOLETA_DE_VENTA_ELECTR_NICA = "Boleta de venta electrónica"
    BOLETA_RESIMPLE_ELECTR_NICA = "Boleta resimple electrónica"


class TdDesTiPagValue(Enum):
    EFECTIVO = "Efectivo"
    CHEQUE = "Cheque"
    TARJETA_DE_CR_DITO = "Tarjeta de crédito"
    TARJETA_DE_D_BITO = "Tarjeta de débito"
    TRANSFERENCIA = "Transferencia"
    GIRO = "Giro"
    BILLETERA_ELECTR_NICA = "Billetera electrónica"
    TARJETA_EMPRESARIAL = "Tarjeta empresarial"
    VALE = "Vale"
    RETENCI_N = "Retención"
    PAGO_POR_ANTICIPO = "Pago por anticipo"
    VALOR_FISCAL = "Valor fiscal"
    VALOR_COMERCIAL = "Valor comercial"
    COMPENSACI_N = "Compensación"
    PERMUTA = "Permuta"
    PAGO_BANCARIO = "Pago bancario"
    PAGO_M_VIL = "Pago Móvil"
    DONACI_N = "Donación"
    PROMOCI_N = "Promoción"
    CONSUMO_INTERNO = "Consumo Interno"
    PAGO_ELECTR_NICO = "Pago Electrónico"


class TdDesTiTran(Enum):
    """
    Descripcion del tipo de transaccion.
    """

    VENTA_DE_MERCADER_A = "Venta de mercadería"
    PRESTACI_N_DE_SERVICIOS = "Prestación de servicios"
    MIXTO_VENTA_DE_MERCADER_A_Y_SERVICIOS = (
        "Mixto (Venta de mercadería y servicios)"
    )
    VENTA_DE_ACTIVO_FIJO = "Venta de activo fijo"
    VENTA_DE_DIVISAS = "Venta de divisas"
    COMPRA_DE_DIVISAS = "Compra de divisas"
    PROMOCI_N_O_ENTREGA_DE_MUESTRAS = "Promoción o entrega de muestras"
    DONACI_N = "Donación"
    ANTICIPO = "Anticipo"
    COMPRA_DE_PRODUCTOS = "Compra de productos"
    COMPRA_DE_SERVICIOS = "Compra de servicios"
    VENTA_DE_CR_DITO_FISCAL = "Venta de crédito fiscal"
    MUESTRAS_M_DICAS_ART_3_RG_24_2014 = "Muestras médicas (Art. 3 RG 24/2014)"


class TdDesTipComValue(Enum):
    GASOLINA = "Gasolina"
    DI_SEL = "Diésel"
    ETANOL = "Etanol"
    GNV = "GNV"
    FLEX = "Flex"


class TdDesTipCons(Enum):
    """
    Descripción del tipo de constancia.
    """

    CONSTANCIA_DE_NO_SER_CONTRIBUYENTE = "Constancia de no ser contribuyente"
    CONSTANCIA_DE_MICROPRODUCTORES = "Constancia de microproductores"


class TdDesTipDocAso(Enum):
    """
    Descripcion del tipo de documento asociado.
    """

    ELECTR_NICO = "Electrónico"
    IMPRESO = "Impreso"
    CONSTANCIA_ELECTR_NICA = "Constancia Electrónica"


class TdDesTipEmi(Enum):
    """
    Descripcion del tipo de emision: 1(Normal). 2(Contingencia).
    """

    NORMAL = "Normal"
    CONTINGENCIA = "Contingencia"


class TdDesTipOpVn(Enum):
    """
    Descripcion del tipo de venta de vehiculos.
    """

    VENTA_A_REPRESENTANTE = "Venta a representante"
    VENTA_AL_CONSUMIDOR_FINAL = "Venta al Consumidor final"
    VENTA_A_GOBIERNO = "Venta a gobierno"
    VENTA_A_FLOTA_DE_VEH_CULOS = "Venta a flota de vehículos"


class TdDtipDoc(Enum):
    """
    Descripcion del tipo de documento de identidad.
    """

    C_DULA_PARAGUAYA = "Cédula paraguaya"
    PASAPORTE = "Pasaporte"
    C_DULA_EXTRANJERA = "Cédula extranjera"
    CARNET_DE_RESIDENCIA = "Carnet de residencia"


class TdDtipDocRecValue(Enum):
    C_DULA_PARAGUAYA = "Cédula paraguaya"
    PASAPORTE = "Pasaporte"
    C_DULA_EXTRANJERA = "Cédula extranjera"
    CARNET_DE_RESIDENCIA = "Carnet de residencia"
    INNOMINADO = "Innominado"
    TARJETA_DIPLOM_TICA_DE_EXONERACI_N_FISCAL = (
        "Tarjeta Diplomática de exoneración fiscal"
    )


class TdTipCons(Enum):
    """
    Tipo de constancia de autofactura electronica.
    """

    VALUE_1 = 1
    VALUE_2 = 2


class TiAfecIva(Enum):
    """
    Forma de afectacion del IVA 1(Gravado), 2(Exonerado), 3(Exento),
    4(Gravado parcial).
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4


class TiCondAnt(Enum):
    """
    Condición del Anticipo 1(Global), 2(Por ítem).
    """

    VALUE_1 = 1
    VALUE_2 = 2


class TiCondOpe(Enum):
    """
    Condicion de la operacion.

    :cvar VALUE_1: Contado
    :cvar VALUE_2: Crédito
    """

    VALUE_1 = 1
    VALUE_2 = 2


class TiDenTarj(Enum):
    """
    Codigo de tipo de tarjeta.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5
    VALUE_6 = 6
    VALUE_99 = 99


class TiForPag(Enum):
    """
    Código de Forma de Pago.
    """

    VALUE_1 = 1
    VALUE_2 = 2


class TiForProPa(Enum):
    """
    Forma de procesamiento del pago. 1(POS), 2(Pago Electronico).
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_9 = 9


class TiModTrans(Enum):
    """
    Modalidad del transporte.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4


class TiMotivTras(Enum):
    """
    Motivo de emisión.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5
    VALUE_6 = 6
    VALUE_7 = 7
    VALUE_8 = 8
    VALUE_9 = 9
    VALUE_10 = 10
    VALUE_11 = 11
    VALUE_12 = 12
    VALUE_13 = 13
    VALUE_14 = 14
    VALUE_99 = 99


class TiRespEmiNr(Enum):
    """
    Responsable por la emisión de la Nota de Remisión Electrónica.

    :cvar VALUE_1: Emisor de la factura
    :cvar VALUE_2: Poseedor de la factura y bienes
    :cvar VALUE_3: Empresa Transportista
    :cvar VALUE_4: Despachante de Aduanas
    :cvar VALUE_5: Agente de transporte o intermediario
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5


class TiRespFlete(Enum):
    """
    Responsable por el costo del flete.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5


class TiTimp(Enum):
    """
    Tipo de impuesto afectado.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5


class TiTipoDoc(Enum):
    """
    Tipos de documentos impresos.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4


class TiTtrans(Enum):
    """
    Tipo de transporte.
    """

    VALUE_1 = 1
    VALUE_2 = 2


class TiTiPago(Enum):
    """
    Codigo de tipo de pago.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5
    VALUE_6 = 6
    VALUE_7 = 7
    VALUE_8 = 8
    VALUE_9 = 9
    VALUE_10 = 10
    VALUE_11 = 11
    VALUE_12 = 12
    VALUE_13 = 13
    VALUE_14 = 14
    VALUE_15 = 15
    VALUE_16 = 16
    VALUE_17 = 17
    VALUE_18 = 18
    VALUE_19 = 19
    VALUE_20 = 20
    VALUE_21 = 21
    VALUE_99 = 99


class TiTipCom(Enum):
    """
    Tipo de combustible.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5
    VALUE_9 = 9


class TiTipDocAso(Enum):
    """
    Tipo de documento asociado.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3


class TiTipOpVn(Enum):
    """
    Tipo de operacion de venta de vehiculos.
    """

    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
