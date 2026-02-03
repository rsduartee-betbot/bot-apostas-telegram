import requests
from config import TOKEN, CHAT_ID
from analise import analisar_jogo

# LISTA DE JOGOS (simulando dados do SofaScore)
jogos_do_dia = [
    {
        "mandante": "Time A",
        "visitante": "Time B",
        "media_gols": 3.1,
        "media_escanteios": 10,
        "forca_mandante": 75,
        "forca_visitante": 60
    },
    {
        "mandante": "Time C",
        "visitante": "Time D",
        "media_gols": 2.2,
        "media_escanteios": 9,
        "forca_mandante": 68,
        "forca_visitante": 65
    },
    {
        "mandante": "Time E",
        "visitante": "Time F",
        "media_gols": 3.4,
        "media_escanteios": 11,
        "forca_mandante": 80,
        "forca_visitante": 55
    }
]

mensagem = "📊 ANÁLISES DO DIA\n\n"

for jogo in jogos_do_dia:
    dicas = analisar_jogo(jogo)

    if not dicas:
        continue

    mensagem += f"⚽ {jogo['mandante']} x {jogo['visitante']}\n"

    for dica in dicas:
        mensagem += f"👉 {dica}\n"

    mensagem += "\n"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

requests.post(url, data={
    "chat_id": CHAT_ID,
    "text": mensagem
})
