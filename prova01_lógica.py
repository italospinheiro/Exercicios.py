tempo_servico = float(input("Digite o tempo de serviço em anos: "))
saldo_fgts = float(input("Digite o saldo do FGTS: "))

if tempo_servico > 1: 
    valor_multa = saldo_fgts * 40/100
    print(f"Direito a multa confirmado. O valor é de R$ {valor_multa:.2f}")
else: 
    print("O trabalhador não possui tempo de serviço superior a 1 ano, portanto não há multa.")