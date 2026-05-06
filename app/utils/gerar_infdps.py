def gerar_id_dps(cod_mun, cnpj, serie, numero):
    cod_mun = str(cod_mun).zfill(7)
    tipo_inscricao = "2"  # CNPJ (no Id da DPS do layout nacional)
    inscricao = str(cnpj).zfill(14)
    serie = str(serie).zfill(5)
    numero = str(numero).zfill(15)

    return f"DPS{cod_mun}{tipo_inscricao}{inscricao}{serie}{numero}"

