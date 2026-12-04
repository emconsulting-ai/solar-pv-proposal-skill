#!/usr/bin/env python3
"""Cálculos da proposta de usina fotovoltaica: usina própria vs energia por assinatura.

Uso:
  python3 calc_solar.py --briefing briefing.json --premissas premissas.json --saida calc.json

briefing.json: {"cliente": "...", "consumo_kwh_mes": 30000, "tarifa_media": 0.95,
                "area_telhado_m2": 2500, "prazo_decisao_dias": 30}
premissas.json: ver references/premissas_exemplo.json
Todo número que depende de hipótese sai com a chave "confirmar": true.
"""
import argparse, json, math
from datetime import date, timedelta


def payback_com_reajuste(investimento, economia_anual, reajuste):
    acumulado, ano = 0.0, 0
    while ano < 50:
        eco = economia_anual * (1 + reajuste) ** ano
        if acumulado + eco >= investimento:
            return round(ano + (investimento - acumulado) / eco, 1)
        acumulado += eco
        ano += 1
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--briefing", required=True)
    ap.add_argument("--premissas", required=True)
    ap.add_argument("--saida", default="calc.json")
    ap.add_argument("--parcela-compensavel", type=float, default=None,
                    help="fração da tarifa compensável pela geração (padrão: premissa, marcada [CONFIRMAR])")
    a = ap.parse_args()
    b = json.load(open(a.briefing, encoding="utf-8"))
    p = json.load(open(a.premissas, encoding="utf-8"))

    perdas = p["perdas"]
    geracao_kwp_mes = p["produtividade_kwh_kwp_dia"] * (1 - perdas) * 30
    kwp = math.ceil(b["consumo_kwh_mes"] / geracao_kwp_mes)
    geracao = kwp * geracao_kwp_mes
    investimento = kwp * 1000 * p["custo_epc_r_wp"]
    parcela = a.parcela_compensavel or p.get("parcela_compensavel_padrao", 0.80)
    tarifa = b["tarifa_media"]

    eco_usina = geracao * tarifa * parcela
    eco_assin = b["consumo_kwh_mes"] * tarifa * parcela * p["desconto_assinatura"]
    reaj = p["reajuste_anual"]
    acum25 = lambda m: sum(m * 12 * (1 + reaj) ** i for i in range(25))

    n_mod = math.ceil(kwp * 1000 / p.get("modulo_wp", 550))
    area = n_mod * p.get("area_modulo_m2", 2.6)
    hoje = date.today()
    out = {
        "cliente": b.get("cliente"),
        "geracao_liquida_kwp_mes": round(geracao_kwp_mes, 2),
        "potencia_kwp": kwp,
        "geracao_estimada_kwh_mes": round(geracao),
        "investimento_r": round(investimento, 2),
        "parcela_compensavel": {"valor": parcela, "confirmar": a.parcela_compensavel is None},
        "usina": {
            "economia_mensal_r": round(eco_usina, 2),
            "payback_simples_anos": round(investimento / (eco_usina * 12), 1),
            "payback_com_reajuste_anos": payback_com_reajuste(investimento, eco_usina * 12, reaj),
            "economia_25_anos_r": round(acum25(eco_usina), 2),
            "nota": "não inclui degradação, O&M nem troca de inversor",
        },
        "assinatura": {
            "economia_mensal_r": round(eco_assin, 2),
            "economia_25_anos_r": round(acum25(eco_assin), 2),
            "investimento_r": 0,
        },
        "bateria_bess": {"custo": "A cotar", "confirmar": True},
        "modulos": n_mod,
        "area_ocupada_m2": round(area),
        "cabe_no_telhado": (area <= b["area_telhado_m2"]) if b.get("area_telhado_m2") else None,
        "datas": {
            "emissao": hoje.isoformat(),
            "decisao_desejada": (hoje + timedelta(days=b.get("prazo_decisao_dias", 30))).isoformat(),
            "validade": (hoje + timedelta(days=p.get("validade_dias", 15))).isoformat(),
        },
    }
    json.dump(out, open(a.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
