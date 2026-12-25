# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T13:21:09.057349+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51790715575
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 61391c1a8bb8fbd1fe9a52babc22272d8c6b9d8a (atomic ledger/results publication)
**Ledger generation:** 5380 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03839 | 85.729 | 79.640 | +5.73% | -1.16% | 2.19x | 2.6 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | STRONG 73/100 | HIGH 65/100 | Watch | WATCH |
| 2 | ETH/USD | 1586.4 | 77.988 | 66.628 | +1.67% | -0.73% | 16.45x | 0.1 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.70768 | 77.146 | 77.831 | +7.51% | -0.22% | 1.04x | 21.4 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5899 | 72.863 | 62.072 | +1.13% | -0.84% | 11.06x | 1.7 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 49545.8 | 70.550 | 60.154 | +0.74% | -0.92% | 3.38x | 0.0 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.81613 | 69.499 | 58.811 | +0.70% | -0.86% | 5.29x | 2.2 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 61.4 | 67.146 | 56.588 | +0.34% | -0.89% | 14.52x | 1.6 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XMR/USD | 388.34 | 63.082 | 59.393 | +1.09% | -0.57% | 1.65x | 6.4 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | FIGHT/USD | 0.02308 | 61.369 | 56.891 | +5.68% | +0.70% | 1.10x | 30.3 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | CC/USD | 0.08368 | 58.221 | 47.623 | +1.43% | -0.17% | 2.14x | 1.2 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BAT/USD | 0.06883 | 56.875 | 66.207 | +9.90% | -0.66% | 0.40x | 24.8 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.928e-06 | 54.932 | 43.227 | +0.46% | -0.66% | 6.54x | 5.1 | 2026-12-25T13:21:00.903097+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.640 | 0.03839 | -1.16% | 2.19x |
| 2 | DGAI/USD | 77.831 | 0.70768 | -0.22% | 1.04x |
| 3 | ETH/USD | 66.628 | 1586.4 | -0.73% | 16.45x |
| 4 | BAT/USD | 66.207 | 0.06883 | -0.66% | 0.40x |
| 5 | SUI/USD | 62.072 | 0.5899 | -0.84% | 11.06x |
| 6 | XBT/USD | 60.154 | 49545.8 | -0.92% | 3.38x |
| 7 | XMR/USD | 59.393 | 388.34 | -0.57% | 1.65x |
| 8 | XRP/USD | 58.811 | 0.81613 | -0.86% | 5.29x |
| 9 | FIGHT/USD | 56.891 | 0.02308 | +0.70% | 1.10x |
| 10 | SOL/USD | 56.588 | 61.4 | -0.89% | 14.52x |
| 11 | CC/USD | 47.623 | 0.08368 | -0.17% | 2.14x |
| 12 | PEPE/USD | 43.227 | 3.928e-06 | -0.66% | 6.54x |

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

- Persisted scans: 5380; predictions: 52258; observations: 3248950.
- Matured sampled outcomes across 1/6/24/48h: 155558; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51790715575 · **Generation:** 5380 · **Legacy run:** 51790715575
**Main quote time:** 2026-12-25T13:21:09.057349+00:00 · **Legacy report time:** 2026-12-25T13:21:34.266622+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03839 | 85.73 | -1.16% | 2.19x | STRONG 73/100 | HIGH 65/100 | Watch |
| 2 | ETH/USD | 1586.4 | 77.99 | -0.73% | 16.45x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD | 0.70768 | 77.15 | -0.22% | 1.04x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 4 | SUI/USD | 0.5899 | 72.86 | -0.84% | 11.06x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 49545.8 | 70.55 | -0.92% | 3.38x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.81613 | 69.50 | -0.86% | 5.29x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 61.4 | 67.15 | -0.89% | 14.52x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | XMR/USD | 388.34 | 63.08 | -0.57% | 1.65x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | FIGHT/USD ⭐ | 0.02308 | 61.37 | +0.70% | 1.10x | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |
| 10 | CC/USD | 0.08368 | 58.22 | -0.17% | 2.14x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | BAT/USD | 0.06883 | 56.88 | -0.66% | 0.40x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 12 | PEPE/USD | 3.928e-06 | 54.93 | -0.66% | 6.54x | MODERATE 57/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02308 | 66.41 | +0.70% | 1.10x | 1744 | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
