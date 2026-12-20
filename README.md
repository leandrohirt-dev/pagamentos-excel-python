# Pagamentos pendentes no Excel com Python e pandas

**[Baixar a planilha da aula (contas.xlsx)](https://raw.githubusercontent.com/leandrohirt-dev/pagamentos-excel-python/main/contas.xlsx)** · [Baixar tudo em ZIP](https://github.com/leandrohirt-dev/pagamentos-excel-python/archive/refs/heads/main.zip) · [Ver o código](resumo.py)

Para acompanhar a aula desde o início, baixe a planilha e crie o arquivo `resumo.py` na mesma pasta. Se preferir testar o programa pronto, baixe o ZIP e extraia os arquivos.

## Como executar

Com o Python instalado, abra o terminal na pasta que contém `contas.xlsx` e `resumo.py`. Instale as bibliotecas e execute o programa.

```shell
python -m pip install pandas openpyxl
python resumo.py
```

## Confira o resultado

O programa usa **10 de junho de 2026** como data de referência. Assim você pode repetir a aula em qualquer dia.

| Situação | Pessoas | Valor a receber |
| --- | --- | ---: |
| Já pagaram | Ana e Eva | R$ 0,00 |
| Em atraso | Bruno e Caio | R$ 200,00 |
| A vencer, incluindo hoje | Bia e Davi | R$ 250,00 |
| **Total** | **4 pendências** | **R$ 450,00** |

Ana e Bruno tinham o mesmo vencimento. Só Bruno aparece em atraso porque Ana já pagou. A conta da Bia vence no dia 10 às 17h. O programa compara apenas os dias, então ela ainda está no prazo. Cada cobrança em aberto entra uma vez na soma.

## Exercício

Em `resumo.py`, troque `2026-06-10` por `2026-06-11`. Antes de executar de novo, tente prever quem passa a ficar em atraso e quanto falta receber.

<details>
<summary>Conferir a resposta</summary>

Bia passa para o grupo de atrasados. As quatro pendências continuam somando R$ 450,00 porque ninguém pagou nesse intervalo.

</details>

## Como testar outros dados

Os dados são fictícios. Use uma linha por cobrança e mantenha os títulos das quatro colunas. Em `Vencimento`, use datas do Excel. Em `Valor`, insira números em reais com até duas casas decimais. Em `Situação`, use exatamente `Pago` ou `Pendente`.
