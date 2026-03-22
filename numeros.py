preco = float(input("Qual o valor do produto: "))
desc = float(input("Qual o valor do desconto? "))

novo_preco = preco - (preco * (desc / 100))

print(f' O valor com deconto é de R$ {novo_preco}')
