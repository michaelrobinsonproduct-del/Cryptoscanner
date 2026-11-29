# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T23:14:20.265557+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46321755051
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** aab526ce02520a2ebc9867488f74dcba895cb698 (atomic ledger/results publication)
**Ledger generation:** 2366 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05329 | 71.882 | 62.436 | +1.20% | -1.11% | 3.20x | 1.9 | 2026-11-29T23:14:12.287548+00:00 | Not calibrated | MODERATE 66/100 | HIGH 65/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1134 | 57.242 | 67.719 | +6.58% | -1.39% | 0.65x | 17.7 | 2026-11-29T23:14:12.287548+00:00 | Not calibrated | WEAK 29/100 | EXTREME 98/100 | Do nothing | WATCH |
| 3 | HYPE/USD | 63.24 | 53.725 | 60.013 | +0.83% | -0.25% | 0.50x | 1.6 | 2026-11-29T23:14:12.287548+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | XAUT/USD | 3661.7 | 49.438 | 33.300 | +0.32% | +0.23% | 6.29x | 1.9 | 2026-11-29T23:14:12.287548+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.395e-06 | 38.800 | 45.719 | +0.56% | -0.59% | 0.60x | 5.9 | 2026-11-29T23:14:12.287548+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PUMP/USD | 0.002589 | 36.534 | 45.955 | +1.97% | -0.27% | 0.19x | 7.7 | 2026-11-29T23:14:12.287548+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | DCR/USD | 10.36 | 35.066 | 36.007 | +0.87% | -0.07% | 0.94x | 1.9 | 2026-11-29T23:14:12.287548+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 67.719 | 0.1134 | -1.39% | 0.65x |
| 2 | NIGHT/USD | 62.436 | 0.05329 | -1.11% | 3.20x |
| 3 | HYPE/USD | 60.013 | 63.24 | -0.25% | 0.50x |
| 4 | PUMP/USD | 45.955 | 0.002589 | -0.27% | 0.19x |
| 5 | PEPE/USD | 45.719 | 3.395e-06 | -0.59% | 0.60x |
| 6 | DCR/USD | 36.007 | 10.36 | -0.07% | 0.94x |
| 7 | XAUT/USD | 33.300 | 3661.7 | +0.23% | 6.29x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 2366; predictions: 20777; observations: 1433308.
- Matured sampled outcomes across 1/6/24/48h: 53069; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 174 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46321755051 · **Generation:** 2366 · **Legacy run:** 46321755051
**Main quote time:** 2026-11-29T23:14:20.265557+00:00 · **Legacy report time:** 2026-11-29T23:15:20.111712+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05329 | 71.88 | -1.11% | 3.20x | MODERATE 66/100 | HIGH 65/100 | Watch |
| 2 | PONS/USD | 0.1134 | 57.24 | -1.39% | 0.65x | WEAK 29/100 | EXTREME 98/100 | Do nothing |
| 3 | HYPE/USD | 63.24 | 53.72 | -0.25% | 0.50x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | XAUT/USD | 3661.7 | 49.44 | +0.23% | 6.29x | STRONG 80/100 | HIGH 60/100 | Watch |
| 5 | PEPE/USD | 3.395e-06 | 38.80 | -0.59% | 0.60x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PUMP/USD | 0.002589 | 36.53 | -0.27% | 0.19x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | DCR/USD | 10.36 | 35.07 | -0.07% | 0.94x | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
