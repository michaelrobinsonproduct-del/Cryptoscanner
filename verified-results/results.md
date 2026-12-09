# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T21:14:29.452136+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48405880907
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** df872c1b54e1e1720b9572f2e8ddc34b922e8d78 (atomic ledger/results publication)
**Ledger generation:** 3590 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1506.51 | 98.743 | 93.256 | +5.47% | +0.71% | 1.20x | 0.1 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XBT/USD | 50139.1 | 96.940 | 97.104 | +6.02% | +0.45% | 0.76x | 0.0 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.85 | 95.132 | 95.860 | +5.95% | +0.16% | 0.85x | 1.6 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.812 | 93.366 | 75.545 | +2.98% | +0.56% | 2.79x | 0.6 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TRUST/USD | 0.07823 | 88.857 | 83.680 | +11.20% | -0.32% | 1.68x | 12.8 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 6 | LINK/USD | 7.44423 | 84.313 | 69.899 | +2.45% | +0.39% | 2.25x | 4.5 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PAXG/USD | 3811.11 | 82.972 | 68.549 | +2.20% | -0.12% | 11.20x | 0.0 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ADA/USD | 0.12994 | 82.420 | 65.424 | +1.90% | +0.40% | 3.30x | 5.7 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 61.9 | 80.292 | 80.231 | +3.72% | +0.55% | 0.73x | 1.6 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AERO/USD | 0.3326 | 72.946 | 68.529 | +6.64% | +1.16% | 0.86x | 21.1 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.0449 | 68.677 | 53.761 | +1.13% | +0.83% | 2.08x | 2.2 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 12 | VVV/USD | 23.965 | 68.077 | 71.942 | +4.21% | +0.11% | 0.56x | 6.7 | 2026-12-09T21:14:20.756196+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 97.104 | 50139.1 | +0.45% | 0.76x |
| 2 | HYPE/USD | 95.860 | 62.85 | +0.16% | 0.85x |
| 3 | ETH/USD | 93.256 | 1506.51 | +0.71% | 1.20x |
| 4 | TRUST/USD | 83.680 | 0.07823 | -0.32% | 1.68x |
| 5 | SOL/USD | 80.231 | 61.9 | +0.55% | 0.73x |
| 6 | XRP/USD | 75.545 | 0.812 | +0.56% | 2.79x |
| 7 | VVV/USD | 71.942 | 23.965 | +0.11% | 0.56x |
| 8 | LINK/USD | 69.899 | 7.44423 | +0.39% | 2.25x |
| 9 | PAXG/USD | 68.549 | 3811.11 | -0.12% | 11.20x |
| 10 | AERO/USD | 68.529 | 0.3326 | +1.16% | 0.86x |
| 11 | ADA/USD | 65.424 | 0.12994 | +0.40% | 3.30x |
| 12 | NIGHT/USD | 53.761 | 0.0449 | +0.83% | 2.08x |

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

- Persisted scans: 3590; predictions: 33808; observations: 2175386.
- Matured sampled outcomes across 1/6/24/48h: 94867; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48405880907 · **Generation:** 3590 · **Legacy run:** 48405880907
**Main quote time:** 2026-12-09T21:14:29.452136+00:00 · **Legacy report time:** 2026-12-09T21:14:58.025783+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1506.51 | 98.74 | +0.71% | 1.20x | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD | 50139.1 | 96.94 | +0.45% | 0.76x | STRONG 78/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 62.85 | 95.13 | +0.16% | 0.85x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD ⭐ | 0.812 | 93.37 | +0.56% | 2.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUST/USD | 0.07823 | 88.86 | -0.32% | 1.68x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 6 | LINK/USD ⭐ | 7.44423 | 84.31 | +0.39% | 2.25x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | PAXG/USD | 3811.11 | 82.97 | -0.12% | 11.20x | STRONG 71/100 | HIGH 61/100 | Watch |
| 8 | ADA/USD | 0.12994 | 82.42 | +0.40% | 3.30x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD | 61.9 | 80.29 | +0.55% | 0.73x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 10 | AERO/USD | 0.3326 | 72.95 | +1.16% | 0.86x | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 11 | NIGHT/USD | 0.0449 | 68.68 | +0.83% | 2.08x | STRONG 89/100 | HIGH 55/100 | Watch |
| 12 | VVV/USD | 23.965 | 68.08 | +0.11% | 0.56x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1506.66 | 100.00 | +0.71% | 1.20x | 53943 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.81224 | 95.74 | +0.56% | 2.79x | 33844 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 7.44423 | 78.18 | +0.39% | 2.25x | 8259 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD | 0.76549 | 77.06 | +0.12% | 1.09x | 40385 | MODERATE 49/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** ETH/USD, XRP/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
