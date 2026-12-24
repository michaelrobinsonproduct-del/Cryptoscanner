# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T13:10:34.180070+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51590888116
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ca38aee8d7cd193cc8161d7106d0ecba15ce1014 (atomic ledger/results publication)
**Ledger generation:** 5275 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1331 | 101.857 | 86.481 | +5.63% | +0.08% | 3.17x | 7.5 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06033 | 100.159 | 77.928 | +9.61% | +1.45% | 4.12x | 15.0 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 750.7 | 94.415 | 91.529 | +5.48% | -0.60% | 1.59x | 3.6 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 48582.8 | 82.062 | 78.493 | +3.36% | +0.21% | 1.25x | 0.0 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VVV/USD | 33.855 | 77.578 | 83.183 | +4.49% | -0.35% | 0.61x | 6.5 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | HYPE/USD | 68.94 | 76.368 | 62.598 | +1.19% | -0.25% | 5.74x | 1.4 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002981 | 75.565 | 84.036 | +6.77% | -0.60% | 0.45x | 10.1 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | ETH/USD | 1567.71 | 74.648 | 73.988 | +2.83% | +0.04% | 1.05x | 1.7 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78974 | 73.221 | 68.923 | +2.00% | +0.33% | 1.27x | 0.1 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5794 | 72.065 | 56.720 | +1.10% | +0.07% | 3.21x | 1.7 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.471 | 71.580 | 76.126 | +7.11% | -0.68% | 0.89x | 8.1 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | SOL/USD | 60.51 | 70.373 | 69.320 | +2.28% | -0.17% | 1.19x | 3.3 | 2026-12-24T13:10:25.800745+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 91.529 | 750.7 | -0.60% | 1.59x |
| 2 | ENA/USD | 86.481 | 0.1331 | +0.08% | 3.17x |
| 3 | PUMP/USD | 84.036 | 0.002981 | -0.60% | 0.45x |
| 4 | VVV/USD | 83.183 | 33.855 | -0.35% | 0.61x |
| 5 | XBT/USD | 78.493 | 48582.8 | +0.21% | 1.25x |
| 6 | STRK/USD | 77.928 | 0.06033 | +1.45% | 4.12x |
| 7 | LIGHTER/USD | 76.126 | 2.471 | -0.68% | 0.89x |
| 8 | ETH/USD | 73.988 | 1567.71 | +0.04% | 1.05x |
| 9 | SOL/USD | 69.320 | 60.51 | -0.17% | 1.19x |
| 10 | XRP/USD | 68.923 | 0.78974 | +0.33% | 1.27x |
| 11 | HYPE/USD | 62.598 | 68.94 | -0.25% | 5.74x |
| 12 | SUI/USD | 56.720 | 0.5794 | +0.07% | 3.21x |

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

- Persisted scans: 5275; predictions: 51042; observations: 3185638.
- Matured sampled outcomes across 1/6/24/48h: 150926; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1111 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51590888116 · **Generation:** 5275 · **Legacy run:** 51590888116
**Main quote time:** 2026-12-24T13:10:34.180070+00:00 · **Legacy report time:** 2026-12-24T13:11:15.326088+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1331 | 101.86 | +0.08% | 3.17x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.06033 | 100.16 | +1.45% | 4.12x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ZEC/USD | 750.7 | 94.41 | -0.60% | 1.59x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD ⭐ | 48582.8 | 82.06 | +0.21% | 1.25x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | VVV/USD | 33.855 | 77.58 | -0.35% | 0.61x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | HYPE/USD | 68.94 | 76.37 | -0.25% | 5.74x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | PUMP/USD | 0.002981 | 75.57 | -0.60% | 0.45x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 8 | ETH/USD | 1567.71 | 74.65 | +0.04% | 1.05x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD ⭐ | 0.78974 | 73.22 | +0.33% | 1.27x | STRONG 82/100 | HIGH 55/100 | Watch |
| 10 | SUI/USD | 0.5794 | 72.07 | +0.07% | 3.21x | STRONG 81/100 | HIGH 55/100 | Watch |
| 11 | LIGHTER/USD | 2.471 | 71.58 | -0.68% | 0.89x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 12 | SOL/USD | 60.51 | 70.37 | -0.17% | 1.19x | MODERATE 45/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48532.1 | 92.60 | +0.21% | 1.25x | 141722 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1332 | 90.72 | +0.08% | 3.17x | 6475 | STRONG 95/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD ⭐ | 0.06017 | 88.59 | +1.45% | 4.12x | 5857 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | CC/USD | 0.08218 | 84.38 | +0.24% | 1.05x | 5742 | STRONG 77/100 | HIGH 67/100 | Watch |
| 5 | XRP/USD ⭐ | 0.78977 | 77.82 | +0.33% | 1.27x | 22182 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, STRK/USD, XBT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
