def analisar_jogo(jogo):
    dicas = []

    # ⚽ GOLS
    pontos_gols = 0
    if jogo["media_gols"] >= 2.5:
        pontos_gols += 1
    if jogo["media_gols"] >= 3.0:
        pontos_gols += 1

    if pontos_gols >= 2:
        dicas.append("⚽ Over 2.5 gols (🟢 ALTA)")
    elif pontos_gols == 1:
        dicas.append("⚽ Over 1.5 gols (🟡 MÉDIA)")

    # 🏆 VENCEDOR
    diferenca_forca = jogo["forca_mandante"] - jogo["forca_visitante"]

    if diferenca_forca >= 10:
        dicas.append(f"🏆 Vitória {jogo['mandante']} (🟢 ALTA)")
    elif diferenca_forca >= 5:
        dicas.append(f"🏆 Vitória {jogo['mandante']} (🟡 MÉDIA)")

    # 🚩 ESCANTEIOS
    if jogo["media_escanteios"] >= 10:
        dicas.append("🚩 Over 8.5 escanteios (🟢 ALTA)")
    elif jogo["media_escanteios"] >= 9:
        dicas.append("🚩 Over 8.5 escanteios (🟡 MÉDIA)")

    return dicas
