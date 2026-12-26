"""Detetive de IA: você classifica melhor que a IA?

O aluno classifica mensagens como golpe ou normal, depois compara
com um classificador simples baseado em palavras-chave.
Conceitos: listas, função, condições, precisão (acertos/total).
"""

MENSAGENS = [
    ("Parabéns! Você ganhou um prêmio, clique aqui para resgatar", "golpe"),
    ("Aula de Python amanhã às 8h na sala 3", "normal"),
    ("Envie sua senha para confirmar sua conta agora", "golpe"),
    ("A reunião de pais foi remarcada para quinta", "normal"),
    ("Clique e ganhe dinheiro fácil sem sair de casa", "golpe"),
    ("O prêmio do concurso de redação sai na sexta", "normal"),
]

PALAVRAS_SUSPEITAS = ["prêmio", "senha", "clique", "ganhe"]


def classificador_ia(texto):
    """IA simples: se tem palavra suspeita, marca como golpe."""
    texto = texto.lower()
    for palavra in PALAVRAS_SUSPEITAS:
        if palavra in texto:
            return "golpe"
    return "normal"


def main():
    print("Classifique cada mensagem: digite G para golpe ou N para normal.\n")
    acertos_aluno = 0
    acertos_ia = 0
    for texto, gabarito in MENSAGENS:
        print(f'Mensagem: "{texto}"')
        resposta = input("Golpe ou normal? (G/N) ").strip().upper()
        chute = "golpe" if resposta == "G" else "normal"
        ia = classificador_ia(texto)
        if chute == gabarito:
            acertos_aluno += 1
        if ia == gabarito:
            acertos_ia += 1
        print(f"  Você: {chute} | IA: {ia} | Verdade: {gabarito}\n")
    total = len(MENSAGENS)
    print(f"Seu placar: {acertos_aluno}/{total}   Placar da IA: {acertos_ia}/{total}")
    print("Repare: a IA erra quando uma palavra suspeita aparece em mensagem normal.")
    print("Isso se chama falso positivo, e é por isso que IA precisa de dados e revisão humana.")


if __name__ == "__main__":
    main()
