"""Constantes compartilhadas."""
from pathlib import Path

MUNICIPIO_IBGE = "3550308"   # São Paulo (7 dígitos)
MUNICIPIO_RAIS = "355030"    # RAIS/PDET usa 6 dígitos
UF = "35"

RAIZ = Path(__file__).resolve().parents[1]
TABELA_MESTRA = RAIZ / "ref" / "tabela_mestra_v1.csv"

# No Colab, apontar para o Drive; localmente, para uma pasta de trabalho.
DRIVE_COLAB = Path(
    "/content/drive/MyDrive/2_PESQUISA/02_PROJETOS-PESQUISA-MODELAGEM/ECONOMIA-CRIATIVA-SP"
)
BRONZE, PRATA, OURO = "01_bronze", "02_prata", "03_ouro"


def pasta_dados() -> Path:
    """Drive no Colab; ./_dados localmente (fora do git)."""
    if DRIVE_COLAB.exists():
        return DRIVE_COLAB
    local = RAIZ / "_dados"
    for sub in (BRONZE, PRATA, OURO):
        (local / sub).mkdir(parents=True, exist_ok=True)
    return local
