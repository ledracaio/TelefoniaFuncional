# 📞 Telefonia — Sistema de Cobrança de Voz, Dados e SMS

[![Desenvolvido por Caio Augusto Ledra](https://img.shields.io/badge/Desenvolvido%20por-Caio%20Augusto%20Ledra-007ACC?style=flat-square)](https://github.com/ledracaio)
[![Linguagem: Python](https://img.shields.io/badge/Linguagem-Python-3776AB?style=flat-square&logo=python)](https://www.python.org/)
[![Paradigma: Funcional](https://img.shields.io/badge/Paradigma-Programação%20Funcional-4B0082?style=flat-square)](https://en.wikipedia.org/wiki/Functional_programming)

## ✨ Descrição do Projeto

**Telefonia** é uma aplicação em **Python** para calcular o custo de uma fatura de telefonia com base no **uso de voz, dados e SMS**, considerando:

- Franquias do plano;
- Excedentes por faixa de consumo;
- Tarifas de roaming;
- Possibilidade de definir faixas personalizadas ou usar faixas padrão.

O objetivo do projeto é aplicar **conceitos de programação funcional**, como **funções puras**, **imutabilidade** e **funções de ordem superior** (`map`, `reduce`).

---

## 📊 Faixas Padrão do Plano

O programa utiliza faixas padrão para cálculo de excedentes, que podem ser mantidas ou personalizadas pelo usuário:

### Voz
| Faixa (minutos excedentes) | Preço por minuto (R$) |
| :--- | :--- |
| 0 a 50 | 0,50 |
| 51 a 100 | 0,40 |
| Acima de 100 | 0,30 |

### Dados
| Faixa (GB excedentes) | Preço por GB (R$) |
| :--- | :--- |
| 0 a 5 | 10,00 |
| 6 a 10 | 8,00 |
| Acima de 10 | 5,00 |

### SMS
| Faixa (mensagens excedentes) | Preço por SMS (R$) |
| :--- | :--- |
| Acima de 0 | 0,20 |

> Observação: os valores acima são aplicados **somente se o usuário optar por usar as faixas padrão**. Caso contrário, é possível definir até 3 faixas personalizadas por serviço.

---

## 🎯 Funcionalidades Chave

| Funcionalidade | Detalhes |
| :--- | :--- |
| **Cálculo de Franquia e Excedente** | Calcula automaticamente quanto do consumo está dentro da franquia e quanto excede. |
| **Cálculo Progressivo por Faixa** | Aplica preços diferenciados para diferentes faixas de consumo de voz e dados. |
| **Cálculo de Roaming** | Considera tarifas adicionais para minutos e GBs usados em roaming. |
| **Validação de Entrada** | Garante que os valores inseridos pelo usuário sejam números positivos. |
| **Resumo Detalhado** | Mostra no terminal o uso, franquia, excedente, custo de roaming e total por serviço. |
| **Customização de Faixas** | Permite que o usuário defina até 3 faixas de preços por serviço ou use as faixas padrão. |

---

## 🏗️ Estrutura do Projeto

```
main.py # Código-fonte principal (execução pelo terminal)
README.md # Documento explicativo e instruções
```

---

## ⚙️ Instalação e Execução

### Pré-requisitos
- [Python 3.8+](https://www.python.org/downloads/)

### 1. Clonar o Repositório

```bash
git clone [https://github.com/ledracaio/TelefoniaPython.git](https://github.com/ledracaio/TelefoniaPython.git)
cd TelefoniaPython
```

### 2. Executar o Programa

```bash
python main.py
```

### 3. Interação
O programa solicitará:

- Uso de voz (minutos), dados (GB) e SMS.
- Minutos/GB em roaming.
- Franquias do plano.
- Tarifas de roaming.
- Se deseja usar faixas padrão ou definir faixas personalizadas.

Após inserir os valores, o programa exibirá o resumo detalhado da fatura no terminal.

## 💡 Exemplo de Entrada e Saída
Entradas simuladas:

```yaml
Minutos utilizados (voz): 180
GB utilizados (dados): 6
SMS enviados: 60
Minutos em roaming: 10
GB em roaming: 1
Franquia voz: 100
Franquia dados: 5
Franquia SMS: 50
Tarifa roaming por minuto: 1
Tarifa roaming por GB: 20
Usar faixas padrão? (s/n): s
```

Saída esperada:

```ruby
--- Resumo da Conta ---
VOZ     Uso: 180       Franq: 100      Exced: 80        C.Exc: R$ 34.0  Roam: R$ 10.0   Total: R$ 44.0
DADOS   Uso: 6          Franq: 5        Exced: 1         C.Exc: R$ 10.0   Roam: R$ 20.0   Total: R$ 30.0
SMS     Uso: 60         Franq: 50       Exced: 10        C.Exc: R$ 2.0   Roam: R$ 0.0    Total: R$ 2.0
------------------------------
TOTAL: R$ 76.0
```

## 🧠 Aplicação de Programação Funcional
✅ Funções Puras
`parse_num()`, `validar_positivo()`, `custo_por_faixas()` e `calcular_servico()` recebem entradas e retornam resultados sem alterar o estado externo.

✅ Imutabilidade
Todos os dados do usuário são armazenados em dicionários e não são alterados diretamente.
Cada cálculo retorna novas estruturas sem modificar os valores originais.

✅ Funções de Ordem Superior
`map()` → Aplica cálculos a todos os serviços (voz, dados, sms).
`reduce()` → Soma os totais dos serviços para gerar o valor final da fatura.

✅ Validação de Entrada
Entrada numérica positiva garantida por funções puras, retornando valor convertido ou mensagem de erro.

👨‍💻 Desenvolvido por
Desenvolvido para a disciplina Linguagem de Programação e Paradigmas — Outubro 2025
Caio Augusto Ledra