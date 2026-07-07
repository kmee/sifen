#!/bin/bash
set -e

echo "=== Gerando bindings do SIFEN ==="

# Documento Electrónico v150
echo "Gerando DE v150..."
xsdata generate pysifen/de/schemas/v150 \
    --package pysifen.de.bindings.v150

# Documento Electrónico v150 — paquete aislado.
#
# La carpeta schemas/v150 mezcla XSD v141 y v150 que definen los mismos tipos
# (tDE, gCamIVA, etc.) en el mismo namespace; al generar la carpeta completa
# esas definiciones colisionan y, en varios casos, prevalece la versión v141.
# Por eso el binding "de_v150" de arriba queda con tipos v141 mezclados.
#
# Este segundo paso genera SOLO desde siRecepDE_v150.xsd (que incluye
# DE_v150.xsd y declara el elemento raíz global <rDE>), por lo que xsdata sigue
# únicamente los includes v150 y produce un root RDe/TDe v150 limpio y coherente
# (dSisFact, gValorRestaItem, dBasExe) en su propio paquete, sin tocar el resto.
# Se usa siRecepDE_v150.xsd y no DE_v150.xsd porque el primero declara <rDE>
# como elemento global cualificado, de modo que RDe.Meta lleva el namespace
# SIFEN (necesario para serializar <rDE xmlns="...">); DE_v150.xsd solo define
# el tipo, no el elemento raíz.
echo "Gerando DE v150 (paquete aislado)..."
xsdata generate pysifen/de/schemas/v150/siRecepDE_v150.xsd \
    --package pysifen.de.bindings.de_v150

echo "=== Bindings gerados com sucesso ==="
