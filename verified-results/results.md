# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T10:56:46.124364+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50279640537
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b530e9ca20d6a865207363ac6e51069aee4756f7 (atomic ledger/results publication)
**Ledger generation:** 4582 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1439.08 | 69.696 | 56.120 | +0.25% | +0.81% | 1.95x | 1.3 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.07563 | 66.691 | 60.551 | +3.33% | +0.52% | 1.36x | 5.3 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.77e-06 | 66.044 | 48.512 | +0.53% | +0.51% | 3.07x | 5.3 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MON/USD | 0.00825 | 65.476 | 69.993 | +3.51% | +0.00% | 0.55x | 12.2 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | DRV/USD | 0.34968 | 64.311 | 70.862 | +10.07% | -0.05% | 0.37x | 16.0 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | LINK/USD | 7.59749 | 62.789 | 65.944 | +1.99% | +0.63% | 0.37x | 3.5 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.39 | 58.960 | 64.066 | +1.41% | +0.28% | 0.35x | 1.6 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10402 | 58.632 | 66.041 | +1.92% | +0.35% | 0.09x | 4.8 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.2413 | 58.056 | 57.050 | +0.52% | +0.40% | 0.90x | 3.1 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BLESS/USD | 0.00982 | 57.596 | 67.259 | +8.14% | -2.93% | 1.50x | 27.5 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.045878 | 53.109 | 56.669 | +0.55% | +0.26% | 0.51x | 0.1 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | WLD/USD | 0.2234 | 52.548 | 48.390 | +0.95% | +0.13% | 1.35x | 4.5 | 2026-12-18T10:56:37.880383+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRV/USD | 70.862 | 0.34968 | -0.05% | 0.37x |
| 2 | MON/USD | 69.993 | 0.00825 | +0.00% | 0.55x |
| 3 | BLESS/USD | 67.259 | 0.00982 | -2.93% | 1.50x |
| 4 | ALGO/USD | 66.041 | 0.10402 | +0.35% | 0.09x |
| 5 | LINK/USD | 65.944 | 7.59749 | +0.63% | 0.37x |
| 6 | HYPE/USD | 64.066 | 63.39 | +0.28% | 0.35x |
| 7 | CC/USD | 60.551 | 0.07563 | +0.52% | 1.36x |
| 8 | NEAR/USD | 57.050 | 2.2413 | +0.40% | 0.90x |
| 9 | XDG/USD | 56.669 | 0.045878 | +0.26% | 0.51x |
| 10 | ETH/USD | 56.120 | 1439.08 | +0.81% | 1.95x |
| 11 | PEPE/USD | 48.512 | 3.77e-06 | +0.51% | 3.07x |
| 12 | WLD/USD | 48.390 | 0.2234 | +0.13% | 1.35x |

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

- Persisted scans: 4582; predictions: 44853; observations: 2769123.
- Matured sampled outcomes across 1/6/24/48h: 134215; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50279640537 · **Generation:** 4582 · **Legacy run:** 50279640537
**Main quote time:** 2026-12-18T10:56:46.124364+00:00 · **Legacy report time:** 2026-12-18T10:57:18.250179+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1439.08 | 69.70 | +0.81% | 1.95x | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.07563 | 66.69 | +0.52% | 1.36x | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD | 3.77e-06 | 66.04 | +0.51% | 3.07x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | MON/USD | 0.00825 | 65.48 | +0.00% | 0.55x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 5 | DRV/USD | 0.34968 | 64.31 | -0.05% | 0.37x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 6 | LINK/USD | 7.59749 | 62.79 | +0.63% | 0.37x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 63.39 | 58.96 | +0.28% | 0.35x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | ALGO/USD | 0.10402 | 58.63 | +0.35% | 0.09x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | NEAR/USD | 2.2413 | 58.06 | +0.40% | 0.90x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | BLESS/USD | 0.00982 | 57.60 | -2.93% | 1.50x | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | XDG/USD | 0.045878 | 53.11 | +0.26% | 0.51x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | WLD/USD | 0.2234 | 52.55 | +0.13% | 1.35x | MODERATE 61/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07563 | 83.25 | +0.52% | 1.36x | 7392 | STRONG 97/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
