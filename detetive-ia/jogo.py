msgs=['ganhe prêmio clique','aula amanhã','envie sua senha']
print([m for m in msgs if any(p in m for p in ['prêmio','senha','clique'])])
