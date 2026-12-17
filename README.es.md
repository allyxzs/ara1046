![ARA 1046 demo](assets/demo.gif)

# ARA 1046 — Guía de Agua Potable

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

**Filtrar, hervir, almacenar, analizar — un sendero de decisión para casa.** Python · local/private · `127.0.0.1:10460` · EN/PT/ES

## Qué hace

ARA 1046 orienta decisiones prácticas sobre el agua potable en casa: desde la fuente, claridad, olor, cortes y tiempo de almacenamiento construye un sendero ordenado (filtrar, hervir, almacenar con seguridad, analizar, contactar a la empresa de agua) con nivel de riesgo.

## Cómo ejecutarlo

Demo determinista sin conexión:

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

Comando principal con el ejemplo incluido:

```sh
./bin/ara1046 guide exemplo/situacao.json
```

Interfaz web (inglés por defecto, selector EN/PT/ES, preferencia guardada):

```sh
./bin/ara1046 serve   # http://127.0.0.1:10460
```

Captura:

![print](assets/print.png)

Gráfico generado por el propio código (comando `grafico`):

![grafico](assets/grafico.svg)

## API (solo local)

- `GET /api/health` → `{"ok":true,"agente":"ara1046","porta":10460}`
- `GET /api/demo`
- `POST /api/guide` with the same JSON shape as `exemplo/situacao.json`

## Pruebas

```sh
make check
```

`make check` ejecuta las pruebas (incluida la cobertura trilingüe de UI/READMEs), regenera `assets/grafico.svg` y lo compara, y ejecuta la demo y el comando principal con el ejemplo.

## Privacidad

Corre solo en `127.0.0.1:10460`. Sin nube, sin telemetría, sin peticiones externas, solo biblioteca estándar, cero dependencias. Tus datos nunca salen de tu máquina.

## Límites honestos

Solo orientación doméstica. Los avisos oficiales de hervir el agua siempre prevalecen sobre esta guía. No reemplaza el análisis de laboratorio, la empresa de agua ni la autoridad sanitaria.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
