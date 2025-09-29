import pandas as pd
from main import calculo_total 

def test_calculo_total():
    # DataFrame de prueba
    df = pd.DataFrame({
        "producto": ["A", "B", "C"],
        "total": [100, 200, 300]
    })

    resultado = calculo_total(df)

    # El total esperado es 100 + 200 + 300 = 600
    assert resultado == 600

def test_dataframe_vacio():
    df = pd.DataFrame({"total": []})
    resultado = calculo_total(df)
    assert resultado == 0


def test_con_valores_negativos():
    df = pd.DataFrame({"total": [100, -50, 200]})
    resultado = calculo_total(df)
    assert resultado == 250  # 100 - 50 + 200