# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T23:11:07.918615+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46534013152
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 0170aa71eae00c2f8d28ab21ffa6d9d0d5b1df36 (atomic ledger/results publication)
**Ledger generation:** 2506 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 825 | 96.667 | 98.002 | +9.94% | +0.83% | 0.45x | 4.0 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04974 | 90.718 | 75.618 | +6.17% | +0.02% | 3.81x | 8.1 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.0846 | 89.911 | 83.978 | +4.42% | +1.28% | 0.95x | 3.9 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7558 | 82.582 | 76.375 | +6.60% | +1.33% | 0.96x | 7.9 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 5 | DRV/USD | 0.40917 | 75.852 | 67.826 | +10.25% | +1.50% | 1.05x | 26.9 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | HYPE/USD | 67 | 67.448 | 65.408 | +1.70% | +1.30% | 0.56x | 3.0 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XLM/USD | 0.123874 | 67.221 | 62.395 | +1.52% | +0.49% | 1.24x | 0.1 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6668 | 67.078 | 66.209 | +1.71% | +0.63% | 0.77x | 1.5 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0590558 | 67.076 | 74.115 | +2.82% | +0.23% | 0.18x | 0.8 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002772 | 63.179 | 65.522 | +4.13% | +1.32% | 0.11x | 10.8 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | DOT/USD | 0.6595 | 60.482 | 65.109 | +4.57% | +0.87% | 0.10x | 1.5 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | SPACE/USD | 0.005953 | 60.073 | 75.285 | +10.00% | -1.75% | 0.35x | 3.3 | 2026-11-30T23:10:59.109017+00:00 | Not calibrated | WEAK 35/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.002 | 825 | +0.83% | 0.45x |
| 2 | NEAR/USD | 83.978 | 3.0846 | +1.28% | 0.95x |
| 3 | TRUMP/USD | 76.375 | 0.7558 | +1.33% | 0.96x |
| 4 | SKY/USD | 75.618 | 0.04974 | +0.02% | 3.81x |
| 5 | SPACE/USD | 75.285 | 0.005953 | -1.75% | 0.35x |
| 6 | XDG/USD | 74.115 | 0.0590558 | +0.23% | 0.18x |
| 7 | DRV/USD | 67.826 | 0.40917 | +1.50% | 1.05x |
| 8 | SUI/USD | 66.209 | 0.6668 | +0.63% | 0.77x |
| 9 | PUMP/USD | 65.522 | 0.002772 | +1.32% | 0.11x |
| 10 | HYPE/USD | 65.408 | 67 | +1.30% | 0.56x |
| 11 | DOT/USD | 65.109 | 0.6595 | +0.87% | 0.10x |
| 12 | XLM/USD | 62.395 | 0.123874 | +0.49% | 1.24x |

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

- Persisted scans: 2506; predictions: 22368; observations: 1518608.
- Matured sampled outcomes across 1/6/24/48h: 58486; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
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

**Writer:** 46534013152 · **Generation:** 2506 · **Legacy run:** 46534013152
**Main quote time:** 2026-11-30T23:11:07.918615+00:00 · **Legacy report time:** 2026-11-30T23:11:52.376762+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 825 | 96.67 | +0.83% | 0.45x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | SKY/USD | 0.04974 | 90.72 | +0.02% | 3.81x | STRONG 90/100 | HIGH 60/100 | Watch |
| 3 | NEAR/USD | 3.0846 | 89.91 | +1.28% | 0.95x | STRONG 75/100 | HIGH 62/100 | Watch |
| 4 | TRUMP/USD | 0.7558 | 82.58 | +1.33% | 0.96x | STRONG 71/100 | HIGH 67/100 | Watch |
| 5 | DRV/USD ⭐ | 0.40917 | 75.85 | +1.50% | 1.05x | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 6 | HYPE/USD | 67 | 67.45 | +1.30% | 0.56x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | XLM/USD | 0.123874 | 67.22 | +0.49% | 1.24x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD | 0.6668 | 67.08 | +0.63% | 0.77x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0590558 | 67.08 | +0.23% | 0.18x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | PUMP/USD | 0.002772 | 63.18 | +1.32% | 0.11x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 11 | DOT/USD | 0.6595 | 60.48 | +0.87% | 0.10x | MODERATE 60/100 | VERY_HIGH 75/100 | Watch |
| 12 | SPACE/USD | 0.005953 | 60.07 | -1.75% | 0.35x | WEAK 35/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AVAX/USD | 6.561 | 79.83 | +0.71% | 2.54x | 5620 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | DRV/USD ⭐ | 0.40858 | 78.47 | +1.50% | 1.05x | 6489 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
