# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T16:45:28.721148+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48998883357
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a5c7b147b4e38944d0409360c65e606127c8c249 (atomic ledger/results publication)
**Ledger generation:** 3919 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FLR/USD | 0.004288 | 88.858 | 71.751 | +6.85% | +0.42% | 2.65x | 9.3 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | STRONG 99/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 732.53 | 83.865 | 68.242 | +2.17% | +0.12% | 6.93x | 4.0 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 57.93 | 76.181 | 61.957 | +1.12% | -0.16% | 2.86x | 1.7 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 48092.3 | 73.168 | 72.285 | +2.47% | -0.31% | 1.25x | 0.0 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | AVAX/USD | 5.778 | 65.517 | 50.950 | +1.73% | -0.09% | 5.11x | 1.7 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LIGHTER/USD | 1.976 | 65.321 | 62.526 | +5.22% | +0.51% | 1.03x | 10.1 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | XLM/USD | 0.124097 | 65.293 | 49.332 | +0.59% | +0.19% | 2.67x | 1.8 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 39.5 | 62.894 | 67.678 | +2.17% | -0.13% | 0.58x | 5.1 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1468.09 | 62.654 | 64.286 | +1.33% | -0.23% | 0.95x | 0.1 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0479449 | 62.209 | 47.188 | +1.41% | +0.00% | 2.53x | 0.3 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ENA/USD | 0.0991 | 61.532 | 59.178 | +2.91% | +0.20% | 1.13x | 10.1 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78618 | 59.787 | 65.551 | +1.56% | +0.04% | 0.41x | 0.8 | 2026-12-12T16:45:20.919630+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 72.285 | 48092.3 | -0.31% | 1.25x |
| 2 | FLR/USD | 71.751 | 0.004288 | +0.42% | 2.65x |
| 3 | ZEC/USD | 68.242 | 732.53 | +0.12% | 6.93x |
| 4 | LTC/USD | 67.678 | 39.5 | -0.13% | 0.58x |
| 5 | XRP/USD | 65.551 | 0.78618 | +0.04% | 0.41x |
| 6 | ETH/USD | 64.286 | 1468.09 | -0.23% | 0.95x |
| 7 | LIGHTER/USD | 62.526 | 1.976 | +0.51% | 1.03x |
| 8 | SOL/USD | 61.957 | 57.93 | -0.16% | 2.86x |
| 9 | ENA/USD | 59.178 | 0.0991 | +0.20% | 1.13x |
| 10 | AVAX/USD | 50.950 | 5.778 | -0.09% | 5.11x |
| 11 | XLM/USD | 49.332 | 0.124097 | +0.19% | 2.67x |
| 12 | XDG/USD | 47.188 | 0.0479449 | +0.00% | 2.53x |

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

- Persisted scans: 3919; predictions: 37265; observations: 2371604.
- Matured sampled outcomes across 1/6/24/48h: 108150; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 842 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48998883357 · **Generation:** 3919 · **Legacy run:** 48998883357
**Main quote time:** 2026-12-12T16:45:28.721148+00:00 · **Legacy report time:** 2026-12-12T16:46:09.786997+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FLR/USD ⭐ | 0.004288 | 88.86 | +0.42% | 2.65x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 732.53 | 83.86 | +0.12% | 6.93x | STRONG 97/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 57.93 | 76.18 | -0.16% | 2.86x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 48092.3 | 73.17 | -0.31% | 1.25x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | AVAX/USD | 5.778 | 65.52 | -0.09% | 5.11x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | LIGHTER/USD ⭐ | 1.976 | 65.32 | +0.51% | 1.03x | STRONG 73/100 | VERY_HIGH 80/100 | Watch |
| 7 | XLM/USD | 0.124097 | 65.29 | +0.19% | 2.67x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 39.5 | 62.89 | -0.13% | 0.58x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD | 1468.09 | 62.65 | -0.23% | 0.95x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0479449 | 62.21 | +0.00% | 2.53x | STRONG 76/100 | HIGH 55/100 | Watch |
| 11 | ENA/USD ⭐ | 0.0991 | 61.53 | +0.20% | 1.13x | STRONG 71/100 | HIGH 68/100 | Watch |
| 12 | XRP/USD | 0.78618 | 59.79 | +0.04% | 0.41x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.82935 | 84.95 | +2.02% | 1.04x | 37147 | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 2 | ZEC/USD ⭐ | 732.53 | 82.92 | +0.12% | 6.93x | 17488 | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | FLR/USD ⭐ | 0.004307 | 73.65 | +0.42% | 2.65x | 2033 | STRONG 92/100 | VERY_HIGH 79/100 | Watch |
| 4 | ENA/USD ⭐ | 0.0993 | 68.86 | +0.20% | 1.13x | 3599 | MODERATE 69/100 | VERY_HIGH 74/100 | Watch |
| 5 | LIGHTER/USD ⭐ | 1.984 | 59.75 | +0.51% | 1.03x | 1139 | MODERATE 65/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** FLR/USD, ZEC/USD, LIGHTER/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
