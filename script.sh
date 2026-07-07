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
# Este segundo paso genera SOLO desde DE_v150.xsd (xsdata sigue únicamente sus
# includes v150), produciendo un root RDe/TDe v150 limpio y coherente
# (dSisFact, gValorRestaItem, dBasExe) en su propio paquete, sin tocar el resto.
echo "Gerando DE v150 (paquete aislado)..."
xsdata generate pysifen/de/schemas/v150/DE_v150.xsd \
    --package pysifen.de.bindings.de_v150

echo "=== Bindings gerados com sucesso ==="
