# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T10:48:39.530065+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48284243508
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 101ca13783a12187544071142e4ca32fec9460b8 (atomic ledger/results publication)
**Ledger generation:** 3534 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48620.7 | 88.400 | 74.629 | +2.81% | -0.25% | 3.23x | 0.0 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 61 | 86.709 | 72.367 | +2.83% | -0.13% | 3.23x | 4.9 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.80189 | 81.092 | 66.816 | +1.70% | -0.14% | 4.95x | 0.1 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 60.51 | 71.603 | 63.909 | +1.39% | -0.35% | 1.94x | 1.7 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.08616 | 71.052 | 71.340 | +8.76% | -0.12% | 1.03x | 19.7 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.08042 | 63.934 | 59.337 | +7.26% | -0.33% | 1.63x | 34.9 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | LTC/USD | 35.51 | 62.712 | 63.601 | +1.63% | +0.03% | 0.90x | 5.6 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XMR/USD | 354.46 | 62.617 | 63.768 | +2.20% | -0.15% | 0.96x | 13.3 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1445.67 | 61.386 | 63.439 | +1.21% | -0.18% | 0.88x | 0.1 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ANTS/USD | 0.3309 | 59.974 | 70.571 | +9.79% | -0.60% | 0.24x | 18.1 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 5.721 | 55.106 | 41.329 | +0.79% | -0.24% | 5.17x | 1.7 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XDG/USD | 0.048878 | 53.265 | 53.719 | +0.73% | -0.17% | 1.04x | 0.5 | 2026-12-09T10:48:31.317519+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 74.629 | 48620.7 | -0.25% | 3.23x |
| 2 | HYPE/USD | 72.367 | 61 | -0.13% | 3.23x |
| 3 | USELESS/USD | 71.340 | 0.08616 | -0.12% | 1.03x |
| 4 | ANTS/USD | 70.571 | 0.3309 | -0.60% | 0.24x |
| 5 | XRP/USD | 66.816 | 0.80189 | -0.14% | 4.95x |
| 6 | SOL/USD | 63.909 | 60.51 | -0.35% | 1.94x |
| 7 | XMR/USD | 63.768 | 354.46 | -0.15% | 0.96x |
| 8 | LTC/USD | 63.601 | 35.51 | +0.03% | 0.90x |
| 9 | ETH/USD | 63.439 | 1445.67 | -0.18% | 0.88x |
| 10 | SYRUP/USD | 59.337 | 0.08042 | -0.33% | 1.63x |
| 11 | XDG/USD | 53.719 | 0.048878 | -0.17% | 1.04x |
| 12 | AVAX/USD | 41.329 | 5.721 | -0.24% | 5.17x |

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

- Persisted scans: 3534; predictions: 33136; observations: 2141943.
- Matured sampled outcomes across 1/6/24/48h: 93346; gap abstentions: 35869. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 633 (sampled only; not a success-rate estimate).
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

**Writer:** 48284243508 · **Generation:** 3534 · **Legacy run:** 48284243508
**Main quote time:** 2026-12-09T10:48:39.530065+00:00 · **Legacy report time:** 2026-12-09T10:49:04.551565+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48620.7 | 88.40 | -0.25% | 3.23x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 61 | 86.71 | -0.13% | 3.23x | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.80189 | 81.09 | -0.14% | 4.95x | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 60.51 | 71.60 | -0.35% | 1.94x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | USELESS/USD | 0.08616 | 71.05 | -0.12% | 1.03x | WEAK 41/100 | VERY_HIGH 79/100 | Watch |
| 6 | SYRUP/USD | 0.08042 | 63.93 | -0.33% | 1.63x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 7 | LTC/USD | 35.51 | 62.71 | +0.03% | 0.90x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 8 | XMR/USD | 354.46 | 62.62 | -0.15% | 0.96x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | ETH/USD | 1445.67 | 61.39 | -0.18% | 0.88x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | ANTS/USD | 0.3309 | 59.97 | -0.60% | 0.24x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 11 | AVAX/USD | 5.721 | 55.11 | -0.24% | 5.17x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 12 | XDG/USD | 0.048878 | 53.27 | -0.17% | 1.04x | WEAK 37/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1237 | 78.49 | +0.56% | 2.70x | 2542 | STRONG 84/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
