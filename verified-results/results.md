# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T09:06:21.530016+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47631163955
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** baf8015d143bb46578b8451c1fd49ad7b1b89515 (atomic ledger/results publication)
**Ledger generation:** 3223 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1392.25 | 82.520 | 88.892 | +4.85% | -0.63% | 0.68x | 0.1 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | BCH/USD | 167.76 | 81.097 | 84.822 | +6.27% | -0.33% | 0.79x | 11.3 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | SOL/USD | 58.89 | 79.805 | 83.116 | +4.14% | -0.41% | 0.87x | 1.7 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 4 | INJ/USD | 5.094 | 77.583 | 83.883 | +4.41% | -0.49% | 0.62x | 3.9 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LTC/USD | 32.72 | 76.914 | 63.895 | +1.49% | -0.40% | 6.17x | 3.1 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BNB/USD | 436.68 | 72.158 | 68.742 | +2.81% | -0.48% | 1.58x | 2.3 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRX/USD | 0.258412 | 71.988 | 57.510 | +1.44% | -0.10% | 5.83x | 2.5 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | UNI/USD | 3.8411 | 71.690 | 71.569 | +2.57% | -0.69% | 1.36x | 2.9 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0457744 | 70.413 | 74.824 | +2.89% | -0.64% | 0.88x | 0.7 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | DRV/USD | 0.34734 | 68.674 | 72.861 | +5.39% | -0.20% | 0.68x | 2.3 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.124e-06 | 67.450 | 73.968 | +3.93% | -0.48% | 0.59x | 9.6 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74022 | 67.281 | 57.914 | +0.43% | -0.56% | 2.22x | 0.1 | 2026-12-06T09:06:14.028913+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 88.892 | 1392.25 | -0.63% | 0.68x |
| 2 | BCH/USD | 84.822 | 167.76 | -0.33% | 0.79x |
| 3 | INJ/USD | 83.883 | 5.094 | -0.49% | 0.62x |
| 4 | SOL/USD | 83.116 | 58.89 | -0.41% | 0.87x |
| 5 | XDG/USD | 74.824 | 0.0457744 | -0.64% | 0.88x |
| 6 | PEPE/USD | 73.968 | 3.124e-06 | -0.48% | 0.59x |
| 7 | DRV/USD | 72.861 | 0.34734 | -0.20% | 0.68x |
| 8 | UNI/USD | 71.569 | 3.8411 | -0.69% | 1.36x |
| 9 | BNB/USD | 68.742 | 436.68 | -0.48% | 1.58x |
| 10 | LTC/USD | 63.895 | 32.72 | -0.40% | 6.17x |
| 11 | XRP/USD | 57.914 | 0.74022 | -0.56% | 2.22x |
| 12 | TRX/USD | 57.510 | 0.258412 | -0.10% | 5.83x |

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

- Persisted scans: 3223; predictions: 29637; observations: 1954707.
- Matured sampled outcomes across 1/6/24/48h: 83030; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 507 (sampled only; not a success-rate estimate).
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

**Writer:** 47631163955 · **Generation:** 3223 · **Legacy run:** 47631163955
**Main quote time:** 2026-12-06T09:06:21.530016+00:00 · **Legacy report time:** 2026-12-06T09:06:46.425098+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1392.25 | 82.52 | -0.63% | 0.68x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 2 | BCH/USD | 167.76 | 81.10 | -0.33% | 0.79x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 3 | SOL/USD | 58.89 | 79.81 | -0.41% | 0.87x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 4 | INJ/USD | 5.094 | 77.58 | -0.49% | 0.62x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 5 | LTC/USD | 32.72 | 76.91 | -0.40% | 6.17x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | BNB/USD | 436.68 | 72.16 | -0.48% | 1.58x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | TRX/USD | 0.258412 | 71.99 | -0.10% | 5.83x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | UNI/USD | 3.8411 | 71.69 | -0.69% | 1.36x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0457744 | 70.41 | -0.64% | 0.88x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | DRV/USD | 0.34734 | 68.67 | -0.20% | 0.68x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 11 | PEPE/USD | 3.124e-06 | 67.45 | -0.48% | 0.59x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.74022 | 67.28 | -0.56% | 2.22x | MODERATE 64/100 | HIGH 61/100 | Watch |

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
