![ARA 1046 demo](assets/demo.gif)

# ARA 1046 — Guia de Água Potável

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

**Filtrar, ferver, armazenar, testar — uma trilha de decisão para casa.** Python · local/private · `127.0.0.1:10460` · EN/PT/ES

## O que faz

ARA 1046 orienta decisões práticas sobre água potável em casa: a partir de fonte, clareza, cheiro, faltas de água e tempo de armazenamento, monta uma trilha ordenada (filtrar, ferver, armazenar com segurança, testar, procurar a concessionária) com nível de risco.

## Como rodar

Demo determinística offline:

```sh
./bin/ara1046 demo
```

```json
{
  "input": {
    "source": "tap",
    "clear": true,
    "odor_or_taste": false,
    "after_outage_or_repair": true,
    "has_filter": true,
    "stored_hours": 30,
    "vulnerable_person": false,
    "official_notice": false
  },
  "risk_level": "medium",
  "risk_points": 28,
  "steps": [
    "flush_taps_after_outage",
    "use_stored_water_soon",
    "filter_before_drinking",
    "boil_one_minute",
    "store_covered_cool",
    "clean_container"
  ],
  "storage_verdict": "use_soon",
  ...
```

Comando principal com o exemplo incluso:

```sh
./bin/ara1046 guide exemplo/situacao.json
```

Interface web (inglês padrão, seletor EN/PT/ES, preferência salva):

```sh
./bin/ara1046 serve   # http://127.0.0.1:10460
```

Print:

![print](assets/print.png)

Gráfico gerado pelo próprio código (comando `grafico`):

![grafico](assets/grafico.svg)

## API (só local)

- `GET /api/health` → `{"ok":true,"agente":"ara1046","porta":10460}`
- `GET /api/demo`
- `POST /api/guide` with the same JSON shape as `exemplo/situacao.json`

## Testes

```sh
make check
```

`make check` roda os testes (incluindo cobertura trilíngue de UI/READMEs), regenera `assets/grafico.svg` e compara, e executa a demo e o comando principal no exemplo.

## Privacidade

Roda só em `127.0.0.1:10460`. Sem nuvem, sem telemetria, sem requisições externas, só biblioteca padrão, zero dependências. Seus dados nunca saem da sua máquina.

## Limites honestos

Orientação doméstica apenas. Avisos oficiais de ferver a água sempre prevalecem sobre este guia. Não substitui análise laboratorial, a concessionária nem a vigilância sanitária.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
