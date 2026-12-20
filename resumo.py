import pandas as pd

contas = pd.read_excel("contas.xlsx")
filtro = contas["Situação"] == "Pendente"
abertas = contas[filtro]
abertas = abertas.sort_values("Vencimento")

hoje = pd.Timestamp("2026-06-10")
dia = abertas["Vencimento"].dt.normalize()
atrasadas = abertas[dia < hoje]
print("Atrasados:", atrasadas["Nome"].tolist())
prazo = abertas[dia >= hoje]
print("A vencer (inclui hoje):", prazo["Nome"].tolist())

pagas = contas[contas["Situação"] == "Pago"]
print("Pagos:", pagas["Nome"].tolist())
total = abertas["Valor"].sum()
print(f"A receber: R$ {total:.2f}".replace(".", ","))
print("Pendências:", len(abertas))
print(abertas)
