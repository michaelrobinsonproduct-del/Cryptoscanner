# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T05:29:54.134967+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46359382189
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 042005912b2dfd59667536ea014647ca4d4f4856 (atomic ledger/results publication)
**Ledger generation:** 2403 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1676.46 | 76.627 | 64.244 | +1.32% | -0.52% | 4.24x | 0.1 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 71.86 | 72.732 | 59.604 | +0.76% | -0.37% | 3.45x | 1.4 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 60207.3 | 71.285 | 57.949 | +0.42% | -0.33% | 8.98x | 0.0 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 67.04 | 65.954 | 66.579 | +1.76% | -0.52% | 1.20x | 1.5 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.94232 | 65.764 | 58.358 | +0.49% | -0.29% | 1.89x | 0.1 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VVV/USD | 25.833 | 62.440 | 51.863 | +0.76% | -0.88% | 4.40x | 8.1 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 763.51 | 62.125 | 64.787 | +1.74% | -0.97% | 1.22x | 4.8 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.9796 | 55.030 | 59.365 | +0.86% | -0.43% | 0.78x | 3.4 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XMR/USD | 410.89 | 51.053 | 54.319 | +0.77% | -2.00% | 1.68x | 12.2 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 10 | UNI/USD | 4.6718 | 50.488 | 38.615 | +0.50% | -0.63% | 2.64x | 4.5 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.533e-06 | 50.393 | 55.446 | +1.79% | -0.25% | 0.62x | 2.8 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 6.426 | 39.139 | 45.074 | +0.63% | -0.48% | 0.65x | 1.6 | 2026-11-30T05:29:45.654972+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 66.579 | 67.04 | -0.52% | 1.20x |
| 2 | ZEC/USD | 64.787 | 763.51 | -0.97% | 1.22x |
| 3 | ETH/USD | 64.244 | 1676.46 | -0.52% | 4.24x |
| 4 | SOL/USD | 59.604 | 71.86 | -0.37% | 3.45x |
| 5 | NEAR/USD | 59.365 | 2.9796 | -0.43% | 0.78x |
| 6 | XRP/USD | 58.358 | 0.94232 | -0.29% | 1.89x |
| 7 | XBT/USD | 57.949 | 60207.3 | -0.33% | 8.98x |
| 8 | PEPE/USD | 55.446 | 3.533e-06 | -0.25% | 0.62x |
| 9 | XMR/USD | 54.319 | 410.89 | -2.00% | 1.68x |
| 10 | VVV/USD | 51.863 | 25.833 | -0.88% | 4.40x |
| 11 | AVAX/USD | 45.074 | 6.426 | -0.48% | 0.65x |
| 12 | UNI/USD | 38.615 | 4.6718 | -0.63% | 2.64x |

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

- Persisted scans: 2403; predictions: 21185; observations: 1455841.
- Matured sampled outcomes across 1/6/24/48h: 54551; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46359382189 · **Generation:** 2403 · **Legacy run:** 46359382189
**Main quote time:** 2026-11-30T05:29:54.134967+00:00 · **Legacy report time:** 2026-11-30T05:30:48.081865+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1676.46 | 76.63 | -0.52% | 4.24x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 71.86 | 72.73 | -0.37% | 3.45x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 60207.3 | 71.29 | -0.33% | 8.98x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 67.04 | 65.95 | -0.52% | 1.20x | WEAK 43/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.94232 | 65.76 | -0.29% | 1.89x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | VVV/USD | 25.833 | 62.44 | -0.88% | 4.40x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 763.51 | 62.13 | -0.97% | 1.22x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | NEAR/USD | 2.9796 | 55.03 | -0.43% | 0.78x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | XMR/USD | 410.89 | 51.05 | -2.00% | 1.68x | WEAK 41/100 | VERY_HIGH 71/100 | Do nothing |
| 10 | UNI/USD | 4.6718 | 50.49 | -0.63% | 2.64x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 11 | PEPE/USD | 3.533e-06 | 50.39 | -0.25% | 0.62x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AVAX/USD | 6.426 | 39.14 | -0.48% | 0.65x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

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
