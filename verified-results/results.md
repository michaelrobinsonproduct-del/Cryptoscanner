# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T12:38:44.120588+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47821486477
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7a6f73c08c02b0ed05475d49b598683b9866cec3 (atomic ledger/results publication)
**Ledger generation:** 3389 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 317.64 | 103.422 | 94.169 | +6.51% | +1.39% | 1.23x | 11.7 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | STRONG 80/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.665e-06 | 80.732 | 83.390 | +4.45% | +0.47% | 0.50x | 5.5 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XRP/USD | 0.79637 | 79.004 | 79.161 | +3.53% | -0.10% | 1.04x | 1.1 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0495608 | 71.508 | 62.663 | +1.15% | -0.11% | 1.94x | 0.8 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRX/USD | 0.266023 | 70.002 | 59.977 | +0.84% | +0.04% | 1.98x | 1.4 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.122512 | 69.365 | 66.374 | +2.38% | -0.12% | 1.36x | 4.8 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | KAS/USD | 0.02752 | 69.285 | 77.103 | +5.48% | -0.04% | 0.24x | 3.6 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ETH/USD | 1466.27 | 68.198 | 71.175 | +2.49% | -0.56% | 0.98x | 2.5 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | STX/USD | 0.2167 | 67.395 | 66.510 | +5.55% | -0.46% | 1.32x | 9.2 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XBT/USD | 47152.5 | 65.374 | 66.559 | +1.65% | -0.63% | 1.20x | 0.0 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SOL/USD | 61.92 | 62.935 | 63.007 | +1.26% | +0.24% | 0.87x | 1.6 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 12 | BCH/USD | 185.82 | 60.940 | 58.687 | +3.01% | +0.12% | 1.17x | 5.9 | 2026-12-07T12:38:35.405348+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 94.169 | 317.64 | +1.39% | 1.23x |
| 2 | PEPE/USD | 83.390 | 3.665e-06 | +0.47% | 0.50x |
| 3 | XRP/USD | 79.161 | 0.79637 | -0.10% | 1.04x |
| 4 | KAS/USD | 77.103 | 0.02752 | -0.04% | 0.24x |
| 5 | ETH/USD | 71.175 | 1466.27 | -0.56% | 0.98x |
| 6 | XBT/USD | 66.559 | 47152.5 | -0.63% | 1.20x |
| 7 | STX/USD | 66.510 | 0.2167 | -0.46% | 1.32x |
| 8 | XLM/USD | 66.374 | 0.122512 | -0.12% | 1.36x |
| 9 | SOL/USD | 63.007 | 61.92 | +0.24% | 0.87x |
| 10 | XDG/USD | 62.663 | 0.0495608 | -0.11% | 1.94x |
| 11 | TRX/USD | 59.977 | 0.266023 | +0.04% | 1.98x |
| 12 | BCH/USD | 58.687 | 185.82 | +0.12% | 1.17x |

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

- Persisted scans: 3389; predictions: 31592; observations: 2055576.
- Matured sampled outcomes across 1/6/24/48h: 89789; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 614 (sampled only; not a success-rate estimate).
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

**Writer:** 47821486477 · **Generation:** 3389 · **Legacy run:** 47821486477
**Main quote time:** 2026-12-07T12:38:44.120588+00:00 · **Legacy report time:** 2026-12-07T12:39:23.558179+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 317.64 | 103.42 | +1.39% | 1.23x | STRONG 90/100 | HIGH 68/100 | Watch |
| 2 | PEPE/USD | 3.665e-06 | 80.73 | +0.47% | 0.50x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | XRP/USD | 0.79637 | 79.00 | -0.10% | 1.04x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 4 | XDG/USD | 0.0495608 | 71.51 | -0.11% | 1.94x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | TRX/USD | 0.266023 | 70.00 | +0.04% | 1.98x | STRONG 70/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.122512 | 69.36 | -0.12% | 1.36x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | KAS/USD | 0.02752 | 69.29 | -0.04% | 0.24x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 8 | ETH/USD | 1466.27 | 68.20 | -0.56% | 0.98x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | STX/USD | 0.2167 | 67.40 | -0.46% | 1.32x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 10 | XBT/USD | 47152.5 | 65.37 | -0.63% | 1.20x | WEAK 43/100 | HIGH 68/100 | Watch |
| 11 | SOL/USD | 61.92 | 62.94 | +0.24% | 0.87x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 12 | BCH/USD ⭐ | 185.82 | 60.94 | +0.12% | 1.17x | MODERATE 65/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 317.35 | 90.09 | +1.39% | 1.23x | 12944 | STRONG 85/100 | HIGH 68/100 | Watch |
| 2 | BCH/USD ⭐ | 185.57 | 71.29 | +0.12% | 1.17x | 4067 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
