from functools import reduce
from typing import Dict, List, Tuple

# FAIXAS PADRÃO
FAIXAS_PADRAO_VOZ = [(50, 0.5), (50, 0.4), (float('inf'), 0.3)]
FAIXAS_PADRAO_DADOS = [(5, 10.0), (5, 8.0), (float('inf'), 5.0)]
FAIXAS_PADRAO_SMS = [(float('inf'), 0.2)]

# FUNÇÕES AUXILIARES

def parse_num(valor_str: str) -> Tuple[bool, float]:
    """Converte string para número float. Retorna (True, número) se válido, senão (False, 0.0)."""
    try:
        num = float(valor_str.replace(',', '.'))
        return (True, num)
    except Exception:
        return (False, 0.0)


def validar_positivo(valor: float) -> bool:
    """Verifica se o valor é numérico e maior ou igual a zero."""
    return isinstance(valor, (int, float)) and valor >= 0


def custo_por_faixas(excedente: float, faixas: List[Tuple[float, float]]) -> float:
    """Calcula o custo total aplicando preços progressivos conforme as faixas."""
    restante = excedente
    custo = 0.0
    acumulado = 0.0

    for limite, preco in faixas:
        if restante <= 0:
            break
        quantidade_na_faixa = min(restante, limite - acumulado)
        custo += quantidade_na_faixa * preco
        acumulado += quantidade_na_faixa
        restante -= quantidade_na_faixa

    return round(custo, 2)


def calcular_servico(uso: float, franquia: float, faixas: List[Tuple[float, float]], tarifa_roaming: float, uso_roaming: float=0.0) -> Dict:
    """Calcula excedente, custos e totais de um serviço (voz, dados, sms)."""
    sobra_de_franquia = max(franquia - uso, 0)
    excedente = max(uso - franquia, 0)

    custo_excedente = custo_por_faixas(excedente, faixas) if excedente > 0 else 0.0
    custo_roaming = round(uso_roaming * tarifa_roaming, 2) if uso_roaming > 0 else 0.0
    total_servico = round(custo_excedente + custo_roaming, 2)

    return {
        'uso': uso,
        'franquia': franquia,
        'sobra_de_franquia': round(sobra_de_franquia, 2),
        'excedente': round(excedente, 2),
        'custo_excedente': custo_excedente,
        'uso_roaming': round(uso_roaming, 2),
        'custo_roaming': custo_roaming,
        'total_servico': total_servico
    }


def ler_e_validar(prompt: str) -> float:
    """Lê um valor do usuário e valida até ser um número positivo."""
    while True:
        entrada = input(prompt).strip()
        valido, numero = parse_num(entrada)
        if not valido:
            print("Entrada inválida. Informe um número válido.")
            continue
        if not validar_positivo(numero):
            print("O número deve ser maior ou igual a zero.")
            continue
        return numero


def ler_faixa(prompt_limite: str, prompt_preco: str) -> Tuple[float, float]:
    """Lê limite e preço de uma faixa garantindo que sejam positivos e válidos."""
    while True:
        lim_input = input(prompt_limite).strip()
        pre_input = input(prompt_preco).strip()

        # Limite
        if lim_input.lower() in ['inf', 'infinito']:
            limite = float('inf')
        else:
            valido_lim, limite = parse_num(lim_input)
            if not valido_lim or limite <= 0:
                print("Limite inválido. Deve ser um número maior que zero ou 'inf'.")
                continue

        # Preço
        valido_pre, preco = parse_num(pre_input)
        if not valido_pre or preco <= 0:
            print("Preço inválido. Deve ser maior que zero.")
            continue

        return (limite, preco)


def calcular_conta(entradas: Dict) -> Dict:
    """Calcula o total e o detalhamento da conta com base nos serviços informados."""
    servicos = list(map(lambda kv: (kv[0], calcular_servico(**kv[1])), entradas.items()))
    resultados = {k: v for k, v in servicos}
    total = reduce(lambda acc, item: round(acc + item[1]['total_servico'], 2), servicos, 0.0)
    total = max(total, 0.0)

    return {
        'resultados': resultados,
        'total': round(total, 2)
    }


def formatar_relatorio(resultado_final: Dict) -> str:
    """Formata o resultado final em texto legível para exibição."""
    linhas = ['--- Resumo da Conta ---']
    res = resultado_final['resultados']

    linhas_servico = list(map(lambda kv: (
        f"{kv[0].upper():<8} Uso: {kv[1]['uso']:<8} Franq: {kv[1]['franquia']:<8} Exced: {kv[1]['excedente']:<8} "
        f"C.Exc: R$ {kv[1]['custo_excedente']:<7} Roam: R$ {kv[1]['custo_roaming']:<7} Total: R$ {kv[1]['total_servico']:<7}"
    ), res.items()))

    linhas.extend(linhas_servico)
    linhas.append('-' * 30)
    linhas.append(f"TOTAL: R$ {resultado_final['total']}")

    return '\n'.join(linhas)


def main():
    """Controla a execução principal do programa: entrada, cálculo e saída."""
    print('Sistema de cobrança - Telefonia (funcional)')
    print('Insira os valores solicitados. Para decimais, use ponto ou vírgula.\n')

    uso_voz = ler_e_validar('Minutos utilizados (voz): ')
    uso_dados = ler_e_validar('GB utilizados (dados): ')
    uso_sms = ler_e_validar('Quantidade de SMS enviados: ')
    uso_voze_roaming = ler_e_validar('Minutos em roaming (voz): ')
    uso_dados_roaming = ler_e_validar('GB em roaming (dados): ')

    print('\nInforme os parâmetros do plano:')
    fran_voz = ler_e_validar('Franquia de minutos (voz): ')
    fran_dados = ler_e_validar('Franquia em GB (dados): ')
    fran_sms = ler_e_validar('Franquia de SMS: ')
    tarifa_roam_voz = ler_e_validar('Tarifa roaming por minuto (R$): ')
    tarifa_roam_dados = ler_e_validar('Tarifa roaming por GB (R$): ')

    print('\nUsar faixas padrão?')
    usar_faixas_padrao = input('(s/n): ').strip().lower()

    if usar_faixas_padrao in ['s', 'sim', '']:
        faixas_voz = FAIXAS_PADRAO_VOZ
        faixas_dados = FAIXAS_PADRAO_DADOS
        faixas_sms = FAIXAS_PADRAO_SMS
    else:
        print('\nDefina 3 faixas para voz:')
        faixas_voz = []
        for i in range(3):
            faixa = ler_faixa(f' Limite da faixa {i+1} (use inf): ', f' Preço por unidade {i+1} (R$): ')
            faixas_voz.append(faixa)

        print('\nDefina 3 faixas para dados:')
        faixas_dados = []
        for i in range(3):
            faixa = ler_faixa(f' Limite da faixa {i+1} (use inf): ', f' Preço por GB {i+1} (R$): ')
            faixas_dados.append(faixa)

        pre_sms = ler_e_validar('Preço por SMS (R$): ')
        while pre_sms <= 0:
            print("Preço de SMS inválido. Deve ser maior que zero.")
            pre_sms = ler_e_validar('Preço por SMS (R$): ')
        faixas_sms = [(float('inf'), pre_sms)]

    entradas = {
        'voz': {
            'uso': uso_voz,
            'franquia': fran_voz,
            'faixas': faixas_voz,
            'tarifa_roaming': tarifa_roam_voz,
            'uso_roaming': uso_voze_roaming
        },
        'dados': {
            'uso': uso_dados,
            'franquia': fran_dados,
            'faixas': faixas_dados,
            'tarifa_roaming': tarifa_roam_dados,
            'uso_roaming': uso_dados_roaming
        },
        'sms': {
            'uso': uso_sms,
            'franquia': fran_sms,
            'faixas': faixas_sms,
            'tarifa_roaming': 0.0,
            'uso_roaming': 0.0
        }
    }

    resultado = calcular_conta(entradas)
    print('\n' + formatar_relatorio(resultado))


if __name__ == '__main__':
    main()
