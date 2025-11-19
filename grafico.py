def grafico():
    print("===== Dados do Grafico =====")

    saudavel = input("1) Numero de pessoas que se acham saudaveis: ")
    poucosaudavel = input("2) Numero de pessoas que se acham pouco saudaveis ")
    
    if saudavel > poucosaudavel:
        print("A pesquisa afirma que existem mais saudaveis do que nao saudaveis")
          
    else:
        print("A pesquisa afirma que existem mais nao saudaveis do que saudaveis")