# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T11:02:14.255155+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50478680430
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7627177891faa159ae26c62ca3ed35ac0d7860ba (atomic ledger/results publication)
**Ledger generation:** 4674 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.22e-06 | 102.356 | 96.267 | +6.59% | -0.52% | 1.87x | 2.4 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0504196 | 100.504 | 85.033 | +5.28% | +0.09% | 5.73x | 0.3 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TAO/USD | 178.7143 | 100.082 | 98.141 | +8.82% | -0.40% | 1.39x | 3.7 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03955 | 92.867 | 96.543 | +10.23% | -0.23% | 0.75x | 2.5 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002849 | 86.854 | 70.975 | +3.86% | +0.18% | 7.02x | 3.5 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 60.01 | 83.684 | 82.317 | +4.02% | -0.10% | 1.19x | 1.7 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2565 | 82.787 | 81.519 | +9.34% | -0.54% | 1.40x | 7.8 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1570.19 | 79.433 | 80.660 | +3.67% | +0.26% | 0.75x | 0.1 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79823 | 78.624 | 80.554 | +3.66% | +0.05% | 0.78x | 0.1 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6174 | 76.102 | 85.144 | +4.54% | -0.02% | 0.10x | 3.2 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XBT/USD | 47170.4 | 74.656 | 77.171 | +3.22% | +0.27% | 0.61x | 0.7 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ZEC/USD | 678.28 | 73.326 | 57.134 | +0.51% | +0.24% | 4.97x | 2.8 | 2026-12-19T11:02:08.456760+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 98.141 | 178.7143 | -0.40% | 1.39x |
| 2 | NIGHT/USD | 96.543 | 0.03955 | -0.23% | 0.75x |
| 3 | PEPE/USD | 96.267 | 4.22e-06 | -0.52% | 1.87x |
| 4 | SUI/USD | 85.144 | 0.6174 | -0.02% | 0.10x |
| 5 | XDG/USD | 85.033 | 0.0504196 | +0.09% | 5.73x |
| 6 | SOL/USD | 82.317 | 60.01 | -0.10% | 1.19x |
| 7 | WLD/USD | 81.519 | 0.2565 | -0.54% | 1.40x |
| 8 | ETH/USD | 80.660 | 1570.19 | +0.26% | 0.75x |
| 9 | XRP/USD | 80.554 | 0.79823 | +0.05% | 0.78x |
| 10 | XBT/USD | 77.171 | 47170.4 | +0.27% | 0.61x |
| 11 | PUMP/USD | 70.975 | 0.002849 | +0.18% | 7.02x |
| 12 | ZEC/USD | 57.134 | 678.28 | +0.24% | 4.97x |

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

- Persisted scans: 4674; predictions: 45952; observations: 2824487.
- Matured sampled outcomes across 1/6/24/48h: 135874; gap abstentions: 44071. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50478680430 · **Generation:** 4674 · **Legacy run:** 50478680430
**Main quote time:** 2026-12-19T11:02:14.255155+00:00 · **Legacy report time:** 2026-12-19T11:02:49.082743+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 4.22e-06 | 102.36 | -0.52% | 1.87x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0504196 | 100.50 | +0.09% | 5.73x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD | 178.7143 | 100.08 | -0.40% | 1.39x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | NIGHT/USD | 0.03955 | 92.87 | -0.23% | 0.75x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.002849 | 86.85 | +0.18% | 7.02x | STRONG 98/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 60.01 | 83.68 | -0.10% | 1.19x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 7 | WLD/USD | 0.2565 | 82.79 | -0.54% | 1.40x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1570.19 | 79.43 | +0.26% | 0.75x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.79823 | 78.62 | +0.05% | 0.78x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.6174 | 76.10 | -0.02% | 0.10x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | XBT/USD | 47170.4 | 74.66 | +0.27% | 0.61x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 12 | ZEC/USD | 678.28 | 73.33 | +0.24% | 4.97x | STRONG 92/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0503719 | 100.00 | +0.09% | 5.73x | 8484 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002849 | 94.29 | +0.18% | 7.02x | 6282 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XDG/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
