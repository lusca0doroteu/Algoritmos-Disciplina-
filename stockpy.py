"""StockPy: controle simples de produtos, estoque e vendas.
"""

import math

produtos = []
vendas = []

PERIODOS = ["Manhã", "Tarde", "Noite", "Madrugada"]


def ler_texto(mensagem):
    """Lê um texto obrigatório."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo=None):
    """Lê um inteiro e repete a pergunta se o valor for inválido."""
    while True:
        try:
            numero = int(input(mensagem))
            if minimo is not None and numero < minimo:
                print(f"Informe um número maior ou igual a {minimo}.")
            else:
                return numero
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")


def ler_preco(mensagem):
    """Lê um preço positivo, aceitando vírgula ou ponto decimal."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            preco = float(texto)
            if math.isfinite(preco) and preco > 0:
                return preco
            print("O preço deve ser maior que zero.")
        except ValueError:
            print("Preço inválido. Exemplo: 89,90.")


def formatar_moeda(valor):
    """Mostra um número como valor em reais com duas casas decimais."""
    return "R$ " + f"{valor:.2f}".replace(".", ",")


def buscar_produto(codigo):
    """Procura e retorna um produto pelo código, ou None se não existir."""
    for produto in produtos:
        if produto["codigo"].casefold() == codigo.casefold():
            return produto
    return None


def situacao_estoque(produto):
    """Classifica o estoque como sem estoque, baixo ou adequado."""
    if produto["estoque"] == 0:
        return "Sem estoque"
    if produto["estoque"] <= produto["minimo"]:
        return "Estoque baixo"
    return "Estoque adequado"


def calcular_faturamento(lista_vendas):
    """Soma o valor total de todas as operações de venda."""
    faturamento = 0
    for venda in lista_vendas:
        faturamento += venda["valor_total"]
    return faturamento


def calcular_unidades_vendidas(lista_vendas):
    """Soma as unidades vendidas em uma lista de operações."""
    unidades = 0
    for venda in lista_vendas:
        unidades += venda["quantidade"]
    return unidades


def unidades_vendidas_produto(codigo):
    """Conta quantas unidades de um produto aparecem no histórico de vendas."""
    total = 0
    for venda in vendas:
        if venda["codigo"].casefold() == codigo.casefold():
            total += venda["quantidade"]
    return total


def faturamento_produto(codigo):
    """Soma os valores de todas as vendas de um produto."""
    total = 0
    for venda in vendas:
        if venda["codigo"].casefold() == codigo.casefold():
            total += venda["valor_total"]
    return total


def confirmar(mensagem):
    """Pede confirmação e retorna True para uma resposta afirmativa."""
    while True:
        resposta = input(mensagem + " (s/n): ").strip().casefold()
        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "não", "nao"):
            return False
        print("Responda com s ou n.")


def exibir_menu():
    """Mostra o menu atualizado do StockPy."""
    print("\n========== STOCKPY ==========")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Consultar produto")
    print("4 - Registrar entrada no estoque")
    print("5 - Registrar venda")
    print("6 - Consultar produtos com estoque baixo")
    print("7 - Consultar resumo de vendas")
    print("8 - Alterar cadastro de produto")
    print("9 - Excluir produto")
    print("10 - Visualizar matriz de vendas")
    print("11 - Consultar análise estatística")
    print("12 - Consultar ranking de produtos")
    print("13 - Realizar busca recursiva")
    print("14 - Calcular valor do estoque por recursão")
    print("15 - Gerar relatório consolidado")
    print("0 - Encerrar aplicação")


def cadastrar_produto():
    """Cadastra um produto depois de validar seus dados."""
    codigo = ler_texto("Código do produto: ")
    if buscar_produto(codigo) is not None:
        print("Já existe um produto com esse código.")
        return

    nome = ler_texto("Nome do produto: ")
    categoria = ler_texto("Categoria: ")
    preco = ler_preco("Preço unitário: R$ ")
    estoque = ler_inteiro("Quantidade inicial em estoque: ", 0)
    minimo = ler_inteiro("Quantidade mínima desejada: ", 0)

    produto = {
        "codigo": codigo,
        "nome": nome,
        "categoria": categoria,
        "preco": preco,
        "estoque": estoque,
        "minimo": minimo,
        "unidades_vendidas": 0,
    }
    produtos.append(produto)
    print("Produto cadastrado com sucesso.")


def listar_produtos():
    """Lista os produtos e mostra a situação atual de cada estoque."""
    if not produtos:
        print("Ainda não há produtos cadastrados.")
        return

    print("\n--- PRODUTOS CADASTRADOS ---")
    for produto in produtos:
        print(f"Código: {produto['codigo']}")
        print(f"Nome: {produto['nome']}")
        print(f"Categoria: {produto['categoria']}")
        print(f"Preço unitário: {formatar_moeda(produto['preco'])}")
        print(f"Quantidade disponível: {produto['estoque']}")
        print(f"Quantidade mínima: {produto['minimo']}")
        print(f"Situação: {situacao_estoque(produto)}")
        print(f"Unidades vendidas: {produto['unidades_vendidas']}")
        print("-" * 40)


def consultar_produto():
    """Procura um produto e exibe todas as suas informações."""
    codigo = ler_texto("Código do produto: ")
    produto = buscar_produto(codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    print("\n--- CONSULTA DE PRODUTO ---")
    print(f"Código: {produto['codigo']}")
    print(f"Produto: {produto['nome']}")
    print(f"Categoria: {produto['categoria']}")
    print(f"Preço unitário: {formatar_moeda(produto['preco'])}")
    print(f"Quantidade atual: {produto['estoque']}")
    print(f"Estoque mínimo: {produto['minimo']}")
    print(f"Situação: {situacao_estoque(produto)}")
    print(f"Unidades vendidas: {produto['unidades_vendidas']}")


def registrar_entrada():
    """Adiciona uma quantidade positiva ao estoque de um produto."""
    codigo = ler_texto("Código do produto: ")
    produto = buscar_produto(codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    quantidade = ler_inteiro("Quantidade recebida: ", 1)
    anterior = produto["estoque"]
    produto["estoque"] += quantidade
    print("Entrada registrada.")
    print(f"Quantidade anterior: {anterior}")
    print(f"Quantidade adicionada: {quantidade}")
    print(f"Novo saldo: {produto['estoque']}")


def escolher_periodo():
    """Mostra os períodos comerciais e retorna o índice selecionado."""
    print("Período da venda:")
    for indice, periodo in enumerate(PERIODOS, start=1):
        print(f"{indice} - {periodo}")
    escolha = ler_inteiro("Escolha o período: ", 1)
    while escolha > len(PERIODOS):
        print("Opção de período inválida.")
        escolha = ler_inteiro("Escolha um período de 1 a 4: ", 1)
    return escolha - 1


def registrar_venda():
    """Registra uma venda de um produto e atualiza seu estoque."""
    codigo = ler_texto("Código do produto: ")
    produto = buscar_produto(codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    quantidade = ler_inteiro("Quantidade a vender: ", 1)
    if quantidade > produto["estoque"]:
        print("Venda não realizada: quantidade maior que o estoque disponível.")
        return

    periodo = escolher_periodo()
    preco_venda = produto["preco"]
    valor_total = preco_venda * quantidade
    vendas.append(
        {
            "codigo": produto["codigo"],
            "categoria": produto["categoria"],
            "quantidade": quantidade,
            "preco_unitario": preco_venda,
            "valor_total": valor_total,
            "periodo": periodo,
        }
    )
    produto["estoque"] -= quantidade
    produto["unidades_vendidas"] += quantidade

    print("\n========== VENDA REALIZADA ==========")
    print(f"Produto: {produto['nome']}")
    print(f"Período: {PERIODOS[periodo]}")
    print(f"Quantidade: {quantidade}")
    print(f"Preço unitário: {formatar_moeda(preco_venda)}")
    print(f"Valor total: {formatar_moeda(valor_total)}")
    print(f"Estoque restante: {produto['estoque']}")


def listar_estoque_baixo():
    """Mostra produtos cuja quantidade atual é menor ou igual ao mínimo."""
    produtos_em_alerta = []
    for produto in produtos:
        if produto["estoque"] <= produto["minimo"]:
            produtos_em_alerta.append(produto)

    if not produtos_em_alerta:
        print("Não existem produtos em situação de alerta.")
        return

    print("\n--- PRODUTOS COM ESTOQUE BAIXO ---")
    for produto in produtos_em_alerta:
        situacao = "Sem estoque" if produto["estoque"] == 0 else "Estoque baixo"
        print(
            f"{produto['codigo']} - {produto['nome']} | "
            f"Atual: {produto['estoque']} | Mínimo: {produto['minimo']} | {situacao}"
        )


def resumo_vendas():
    """Mostra os indicadores básicos de vendas pedidos na primeira etapa."""
    faturamento = calcular_faturamento(vendas)
    unidades = calcular_unidades_vendidas(vendas)
    operacoes = len(vendas)
    ticket_medio = 0
    if operacoes > 0:
        ticket_medio = faturamento / operacoes

    produtos_em_alerta = 0
    for produto in produtos:
        if produto["estoque"] <= produto["minimo"]:
            produtos_em_alerta += 1

    print("\n--- RESUMO DE VENDAS ---")
    print(f"Total de produtos: {len(produtos)}")
    print(f"Total de vendas: {operacoes}")
    print(f"Unidades vendidas: {unidades}")
    print(f"Faturamento: {formatar_moeda(faturamento)}")
    if operacoes == 0:
        print("Ticket médio: nenhuma venda foi realizada.")
    else:
        print(f"Ticket médio: {formatar_moeda(ticket_medio)}")
    print(f"Produtos em alerta: {produtos_em_alerta}")


def alterar_produto():
    """Permite alterar dados cadastrais sem modificar o estoque atual."""
    codigo = ler_texto("Código do produto que deseja alterar: ")
    produto = buscar_produto(codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    while True:
        print("\n--- ALTERAR PRODUTO ---")
        print("1 - Nome")
        print("2 - Categoria")
        print("3 - Preço unitário")
        print("4 - Estoque mínimo")
        print("0 - Finalizar alterações")
        opcao = ler_inteiro("Qual informação deseja alterar? ")

        match opcao:
            case 1:
                produto["nome"] = ler_texto("Novo nome: ")
                print("Nome atualizado.")
            case 2:
                produto["categoria"] = ler_texto("Nova categoria: ")
                print("Categoria atualizada.")
            case 3:
                produto["preco"] = ler_preco("Novo preço unitário: R$ ")
                print("Preço atualizado.")
            case 4:
                produto["minimo"] = ler_inteiro("Novo estoque mínimo: ", 0)
                print("Estoque mínimo atualizado.")
            case 0:
                break
            case _:
                print("Opção inválida.")

    print("Quantidade disponível só muda por entrada ou venda.")


def excluir_produto():
    """Exclui um produto sem vendas após confirmação."""
    codigo = ler_texto("Código do produto que deseja excluir: ")
    produto = buscar_produto(codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    if unidades_vendidas_produto(produto["codigo"]) > 0:
        print("O produto não pode ser excluído porque possui histórico de vendas.")
        return

    if confirmar(f"Confirma a exclusão de '{produto['nome']}'?"):
        produtos.remove(produto)
        print("Produto excluído.")
    else:
        print("Exclusão cancelada.")


def construir_matriz_vendas():
    """Monta uma matriz com uma linha por produto e uma coluna por período."""
    matriz = [[0 for _ in PERIODOS] for _ in produtos]

    # A matriz é reconstruída a partir das vendas para manter os totais atuais.
    for venda in vendas:
        if venda["periodo"] is not None:
            for indice_produto in range(len(produtos)):
                if produtos[indice_produto]["codigo"].casefold() == venda["codigo"].casefold():
                    matriz[indice_produto][venda["periodo"]] += venda["quantidade"]
                    break
    return matriz


def exibir_matriz_vendas():
    """Exibe as unidades vendidas por produto e por período comercial."""
    if not produtos:
        print("Cadastre produtos para visualizar a matriz de vendas.")
        return

    matriz = construir_matriz_vendas()
    totais_periodos = [0 for _ in PERIODOS]

    print("\n--- MATRIZ DE VENDAS ---")
    print("Produto".ljust(25), end="")
    for periodo in PERIODOS:
        print(f"{periodo:>13}", end="")
    print(f"{'Total':>10}")

    for indice_produto in range(len(produtos)):
        produto = produtos[indice_produto]
        identificacao = f"{produto['nome'][:18]} ({produto['codigo']})"
        print(identificacao.ljust(25), end="")
        total_produto = 0
        for indice_periodo in range(len(PERIODOS)):
            quantidade = matriz[indice_produto][indice_periodo]
            print(f"{quantidade:>13}", end="")
            total_produto += quantidade
            totais_periodos[indice_periodo] += quantidade
        print(f"{total_produto:>10}")

    print("Total por período".ljust(25), end="")
    for total in totais_periodos:
        print(f"{total:>13}", end="")
    print()


def buscar_produto_recursivo(lista_produtos, codigo, indice_busca):
    """Busca um produto recursivamente, sem usar laços nesta função."""
    if indice_busca >= len(lista_produtos):
        return None
    if lista_produtos[indice_busca]["codigo"].casefold() == codigo.casefold():
        return lista_produtos[indice_busca]
    return buscar_produto_recursivo(lista_produtos, codigo, indice_busca + 1)


def calcular_valor_estoque_recursivo(lista_produtos, indice):
    """Soma preço vezes quantidade disponível usando recursividade."""
    if indice >= len(lista_produtos):
        return 0
    valor_produto = lista_produtos[indice]["preco"] * lista_produtos[indice]["estoque"]
    return valor_produto + calcular_valor_estoque_recursivo(lista_produtos, indice + 1)


def realizar_busca_recursiva():
    """Compara a busca convencional com a busca recursiva."""
    codigo = ler_texto("Código do produto: ")
    produto_comum = buscar_produto(codigo)
    produto_recursivo = buscar_produto_recursivo(produtos, codigo, 0)

    if produto_comum is None:
        print("Produto não encontrado pelas duas buscas.")
    else:
        print(f"Busca convencional: {produto_comum['codigo']} - {produto_comum['nome']}")
        print(f"Busca recursiva: {produto_recursivo['codigo']} - {produto_recursivo['nome']}")
        if produto_comum is produto_recursivo:
            print("As duas buscas retornaram o mesmo produto.")


def calcular_ticket_medio():
    """Retorna faturamento dividido pelo número de operações, ou zero."""
    if not vendas:
        return 0
    return calcular_faturamento(vendas) / len(vendas)


def analisar_vendas():
    """Apresenta indicadores estatísticos de vendas e do estoque atual."""
    faturamento = calcular_faturamento(vendas)
    unidades = calcular_unidades_vendidas(vendas)
    ticket = calcular_ticket_medio()
    valor_estoque = calcular_valor_estoque_recursivo(produtos, 0)

    print("\n--- ANÁLISE ESTATÍSTICA DE VENDAS ---")
    print(f"Faturamento total: {formatar_moeda(faturamento)}")
    print(f"Total de unidades vendidas: {unidades}")
    if vendas:
        print(f"Ticket médio: {formatar_moeda(ticket)}")
    else:
        print("Ticket médio: nenhuma venda foi realizada.")

    produtos_vendidos = []
    for produto in produtos:
        quantidade = unidades_vendidas_produto(produto["codigo"])
        if quantidade > 0:
            produtos_vendidos.append((produto, quantidade))
    produtos_vendidos.sort(key=lambda item: (-item[1], item[0]["nome"].casefold()))

    if produtos_vendidos:
        mais_vendido = produtos_vendidos[0]
        menos_vendido = sorted(
            produtos_vendidos,
            key=lambda item: (item[1], item[0]["nome"].casefold()),
        )[0]
        print(f"Produto mais vendido: {mais_vendido[0]['nome']} ({mais_vendido[1]} unidades)")
        print(f"Produto menos vendido com vendas: {menos_vendido[0]['nome']} ({menos_vendido[1]} unidades)")
    else:
        print("Produto mais vendido: ainda não há vendas.")
        print("Produto menos vendido com vendas: ainda não há vendas.")

    if vendas:
        maior_venda = max(vendas, key=lambda venda: venda["valor_total"])
        menor_venda = min(vendas, key=lambda venda: venda["valor_total"])
        produto_maior = buscar_produto(maior_venda["codigo"])
        produto_menor = buscar_produto(menor_venda["codigo"])
        print(
            f"Maior venda: {formatar_moeda(maior_venda['valor_total'])} "
            f"({produto_maior['nome']}, {maior_venda['quantidade']} unidade(s))"
        )
        print(
            f"Menor venda: {formatar_moeda(menor_venda['valor_total'])} "
            f"({produto_menor['nome']}, {menor_venda['quantidade']} unidade(s))"
        )
    else:
        print("Maior venda: nenhuma venda registrada.")
        print("Menor venda: nenhuma venda registrada.")

    print(f"Valor estimado do estoque: {formatar_moeda(valor_estoque)}")


def gerar_ranking_produtos():
    """Ordena uma nova lista de produtos vendidos, sem alterar os cadastros."""
    ranking = []
    for produto in produtos:
        unidades = unidades_vendidas_produto(produto["codigo"])
        if unidades > 0:
            ranking.append((produto, unidades, faturamento_produto(produto["codigo"])))

    ranking.sort(key=lambda item: (-item[1], item[0]["nome"].casefold()))
    if not ranking:
        print("Ainda não há produtos vendidos para montar o ranking.")
        return

    print("\n--- RANKING DE PRODUTOS MAIS VENDIDOS ---")
    for posicao, item in enumerate(ranking, start=1):
        produto, unidades, faturamento = item
        print(
            f"{posicao}. {produto['codigo']} - {produto['nome']} | "
            f"Categoria: {produto['categoria']} | Unidades: {unidades} | "
            f"Faturamento: {formatar_moeda(faturamento)}"
        )


def gerar_relatorio_consolidado():
    """Gera o relatório final com totais por produto, categoria e período."""
    faturamento = calcular_faturamento(vendas)
    unidades_vendidas = calcular_unidades_vendidas(vendas)
    ticket = calcular_ticket_medio()
    valor_estoque = calcular_valor_estoque_recursivo(produtos, 0)

    unidades_disponiveis = 0
    produtos_em_alerta = 0
    categorias = {}
    receita_por_produto = []
    for produto in produtos:
        unidades_disponiveis += produto["estoque"]
        if produto["estoque"] <= produto["minimo"]:
            produtos_em_alerta += 1

        chave_categoria = produto["categoria"].casefold()
        if chave_categoria not in categorias:
            categorias[chave_categoria] = {"nome": produto["categoria"]}
        receita_produto = faturamento_produto(produto["codigo"])
        receita_por_produto.append((produto, receita_produto))

    # A categoria de cada venda é guardada no momento da venda. Assim, uma
    # alteração cadastral posterior não reclassifica receitas passadas.
    faturamento_categoria = {}
    nomes_categoria = {}
    for venda in vendas:
        chave = venda["categoria"].casefold()
        if chave not in faturamento_categoria:
            faturamento_categoria[chave] = 0
            nomes_categoria[chave] = venda["categoria"]
        faturamento_categoria[chave] += venda["valor_total"]

    matriz = construir_matriz_vendas()
    totais_periodos = [0 for _ in PERIODOS]
    for linha in matriz:
        for indice_periodo in range(len(PERIODOS)):
            totais_periodos[indice_periodo] += linha[indice_periodo]

    print("\n--- RELATÓRIO GERENCIAL CONSOLIDADO ---")
    print(f"Produtos cadastrados: {len(produtos)}")
    print(f"Categorias existentes: {len(categorias)}")
    print(f"Unidades disponíveis: {unidades_disponiveis}")
    print(f"Unidades vendidas: {unidades_vendidas}")
    print(f"Operações de venda: {len(vendas)}")
    print(f"Faturamento acumulado: {formatar_moeda(faturamento)}")
    if vendas:
        print(f"Ticket médio: {formatar_moeda(ticket)}")
    else:
        print("Ticket médio: nenhuma venda foi realizada.")
    print(f"Valor estimado do estoque atual: {formatar_moeda(valor_estoque)}")

    produtos_vendidos = []
    for produto in produtos:
        quantidade = unidades_vendidas_produto(produto["codigo"])
        if quantidade > 0:
            produtos_vendidos.append((produto, quantidade))
    produtos_vendidos.sort(key=lambda item: (-item[1], item[0]["nome"].casefold()))
    if produtos_vendidos:
        print(f"Produto mais vendido: {produtos_vendidos[0][0]['nome']}")
    else:
        print("Produto mais vendido: sem vendas registradas.")

    receita_por_produto.sort(key=lambda item: (-item[1], item[0]["nome"].casefold()))
    if receita_por_produto and receita_por_produto[0][1] > 0:
        print(
            f"Produto com maior faturamento: {receita_por_produto[0][0]['nome']} "
            f"({formatar_moeda(receita_por_produto[0][1])})"
        )
    else:
        print("Produto com maior faturamento: sem vendas registradas.")

    if faturamento_categoria:
        categorias_ordenadas = sorted(
            faturamento_categoria.items(),
            key=lambda item: (-item[1], nomes_categoria[item[0]].casefold()),
        )
        maior_categoria = categorias_ordenadas[0]
        print(
            f"Categoria com maior faturamento: {nomes_categoria[maior_categoria[0]]} "
            f"({formatar_moeda(maior_categoria[1])})"
        )
    else:
        print("Categoria com maior faturamento: sem vendas registradas.")

    print(f"Produtos em situação de estoque baixo: {produtos_em_alerta}")
    if max(totais_periodos, default=0) > 0:
        maior_periodo = max(
            range(len(PERIODOS)), key=lambda indice: (totais_periodos[indice], -indice)
        )
        print(
            f"Período com mais unidades vendidas: {PERIODOS[maior_periodo]} "
            f"({totais_periodos[maior_periodo]} unidades)"
        )
    elif unidades_vendidas > 0:
        print("Período com mais unidades vendidas: há vendas antigas sem período registrado.")
    else:
        print("Período com mais unidades vendidas: sem vendas registradas.")


def main():
    """Mantém o menu aberto até a opção de encerramento."""
    while True:
        exibir_menu()
        opcao = ler_inteiro("Informe a opção desejada: ")

        match opcao:
            case 1:
                cadastrar_produto()
            case 2:
                listar_produtos()
            case 3:
                consultar_produto()
            case 4:
                registrar_entrada()
            case 5:
                registrar_venda()
            case 6:
                listar_estoque_baixo()
            case 7:
                resumo_vendas()
            case 8:
                alterar_produto()
            case 9:
                excluir_produto()
            case 10:
                exibir_matriz_vendas()
            case 11:
                analisar_vendas()
            case 12:
                gerar_ranking_produtos()
            case 13:
                realizar_busca_recursiva()
            case 14:
                valor_estoque = calcular_valor_estoque_recursivo(produtos, 0)
                print(f"Valor calculado recursivamente: {formatar_moeda(valor_estoque)}")
            case 15:
                gerar_relatorio_consolidado()
            case 0:
                print("Aplicação encerrada.")
                break
            case _:
                print("Opção inválida. Escolha uma opção do menu.")


if __name__ == "__main__":
    main()
