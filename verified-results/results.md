# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T15:11:32.934310+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51610810690
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 809c002d204a7bf4d4a21abb10d67c24f24d757d (atomic ledger/results publication)
**Ledger generation:** 5285 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 779.27 | 113.803 | 95.057 | +9.49% | +0.75% | 3.45x | 9.9 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 49638.4 | 112.949 | 91.613 | +5.60% | +1.27% | 3.22x | 5.2 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.003104 | 111.246 | 87.443 | +11.17% | +2.42% | 2.17x | 9.7 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.81718 | 110.961 | 93.733 | +5.54% | +0.45% | 8.21x | 0.1 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ENA/USD | 0.1332 | 103.967 | 90.114 | +5.71% | +0.61% | 2.08x | 7.5 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1592.8 | 101.087 | 84.327 | +4.48% | +1.13% | 2.11x | 4.0 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SOL/USD | 61.83 | 100.078 | 85.783 | +4.51% | +0.97% | 1.95x | 1.6 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | HYPE/USD | 69.75 | 86.865 | 70.210 | +2.38% | +0.72% | 2.30x | 2.9 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XLM/USD | 0.12105 | 82.537 | 76.760 | +5.07% | +1.16% | 1.00x | 6.0 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04843 | 82.216 | 77.286 | +6.21% | +0.71% | 1.14x | 4.1 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 11 | CC/USD | 0.08314 | 80.010 | 71.036 | +5.24% | +0.06% | 1.87x | 1.2 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 12 | INJ/USD | 5.334 | 78.426 | 76.337 | +6.77% | +0.43% | 0.99x | 7.5 | 2026-12-24T15:11:24.461534+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 95.057 | 779.27 | +0.75% | 3.45x |
| 2 | XRP/USD | 93.733 | 0.81718 | +0.45% | 8.21x |
| 3 | XBT/USD | 91.613 | 49638.4 | +1.27% | 3.22x |
| 4 | ENA/USD | 90.114 | 0.1332 | +0.61% | 2.08x |
| 5 | PUMP/USD | 87.443 | 0.003104 | +2.42% | 2.17x |
| 6 | SOL/USD | 85.783 | 61.83 | +0.97% | 1.95x |
| 7 | ETH/USD | 84.327 | 1592.8 | +1.13% | 2.11x |
| 8 | HBAR/USD | 77.286 | 0.04843 | +0.71% | 1.14x |
| 9 | XLM/USD | 76.760 | 0.12105 | +1.16% | 1.00x |
| 10 | INJ/USD | 76.337 | 5.334 | +0.43% | 0.99x |
| 11 | CC/USD | 71.036 | 0.08314 | +0.06% | 1.87x |
| 12 | HYPE/USD | 70.210 | 69.75 | +0.72% | 2.30x |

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

- Persisted scans: 5285; predictions: 51162; observations: 3191668.
- Matured sampled outcomes across 1/6/24/48h: 151332; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1117 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51610810690 · **Generation:** 5285 · **Legacy run:** 51610810690
**Main quote time:** 2026-12-24T15:11:32.934310+00:00 · **Legacy report time:** 2026-12-24T15:11:59.153628+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 779.27 | 113.80 | +0.75% | 3.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 49638.4 | 112.95 | +1.27% | 3.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.003104 | 111.25 | +2.42% | 2.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.81718 | 110.96 | +0.45% | 8.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ENA/USD ⭐ | 0.1332 | 103.97 | +0.61% | 2.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1592.8 | 101.09 | +1.13% | 2.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 61.83 | 100.08 | +0.97% | 1.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | HYPE/USD | 69.75 | 86.87 | +0.72% | 2.30x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 9 | XLM/USD | 0.12105 | 82.54 | +1.16% | 1.00x | STRONG 71/100 | HIGH 62/100 | Watch |
| 10 | HBAR/USD ⭐ | 0.04843 | 82.22 | +0.71% | 1.14x | STRONG 86/100 | HIGH 67/100 | Watch |
| 11 | CC/USD ⭐ | 0.08314 | 80.01 | +0.06% | 1.87x | STRONG 85/100 | HIGH 60/100 | Watch |
| 12 | INJ/USD | 5.334 | 78.43 | +0.43% | 0.99x | MODERATE 69/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49682.5 | 100.00 | +1.27% | 3.22x | 142120 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 779.5 | 98.45 | +0.75% | 3.45x | 38764 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 61.95 | 96.99 | +0.97% | 1.95x | 31260 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.81907 | 94.34 | +0.45% | 8.21x | 28808 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1593.06 | 94.28 | +1.13% | 2.11x | 47036 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PUMP/USD ⭐ | 0.003096 | 92.30 | +2.42% | 2.17x | 7710 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 7 | ADA/USD | 0.133135 | 90.90 | +1.17% | 11.89x | 6717 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 8 | ENA/USD ⭐ | 0.1331 | 90.46 | +0.61% | 2.08x | 6939 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | CC/USD ⭐ | 0.08314 | 89.22 | +0.06% | 1.87x | 5629 | STRONG 90/100 | HIGH 60/100 | Watch |
| 10 | SUI/USD | 0.5906 | 85.62 | +0.82% | 1.96x | 5289 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 11 | HBAR/USD ⭐ | 0.04838 | 82.97 | +0.71% | 1.14x | 3881 | STRONG 86/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ZEC/USD, XBT/USD, PUMP/USD, XRP/USD, ENA/USD, ETH/USD, SOL/USD, HBAR/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
