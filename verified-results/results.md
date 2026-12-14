# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T12:52:34.801201+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49290031213
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7b7b34299ffaab3ed80694c6f3b7eb4cd3946fe6 (atomic ledger/results publication)
**Ledger generation:** 4110 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00727 | 79.017 | 77.149 | +7.54% | +1.11% | 0.63x | 13.8 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TAO/USD | 153.2291 | 68.519 | 65.818 | +3.34% | +1.25% | 0.65x | 11.0 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8057 | 64.729 | 63.615 | +9.96% | -2.65% | 2.43x | 29.8 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.129428 | 59.979 | 37.574 | +1.07% | +1.48% | 3.26x | 5.6 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09453 | 59.201 | 47.647 | +1.70% | -0.69% | 7.60x | 9.5 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | UNI/USD | 4.0141 | 53.253 | 46.259 | +1.47% | +0.05% | 1.67x | 6.0 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 7 | HYPE/USD | 61.87 | 49.606 | 58.167 | +0.68% | -0.74% | 0.51x | 3.2 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.277959 | 47.055 | 39.683 | +0.64% | +0.06% | 1.71x | 0.0 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.0582 | 46.133 | 30.789 | +0.71% | +0.07% | 10.50x | 12.0 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 10 | TIA/USD | 0.2431 | 43.752 | 51.448 | +3.31% | +0.00% | 0.23x | 8.2 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04749 | 41.467 | 34.553 | +0.59% | +0.32% | 1.53x | 4.2 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |
| 12 | CC/USD | 0.07163 | 41.413 | 45.398 | +2.14% | +0.04% | 0.58x | 5.6 | 2026-12-14T12:52:27.833013+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.149 | 0.00727 | +1.11% | 0.63x |
| 2 | TAO/USD | 65.818 | 153.2291 | +1.25% | 0.65x |
| 3 | TRUMP/USD | 63.615 | 0.8057 | -2.65% | 2.43x |
| 4 | HYPE/USD | 58.167 | 61.87 | -0.74% | 0.51x |
| 5 | TIA/USD | 51.448 | 0.2431 | +0.00% | 0.23x |
| 6 | ALGO/USD | 47.647 | 0.09453 | -0.69% | 7.60x |
| 7 | UNI/USD | 46.259 | 4.0141 | +0.05% | 1.67x |
| 8 | CC/USD | 45.398 | 0.07163 | +0.04% | 0.58x |
| 9 | TRX/USD | 39.683 | 0.277959 | +0.06% | 1.71x |
| 10 | CAP/USD | 37.574 | 0.129428 | +1.48% | 3.26x |
| 11 | HBAR/USD | 34.553 | 0.04749 | +0.32% | 1.53x |
| 12 | FARTCOIN/USD | 30.789 | 0.0582 | +0.07% | 10.50x |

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

- Persisted scans: 4110; predictions: 39493; observations: 2486576.
- Matured sampled outcomes across 1/6/24/48h: 117166; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49290031213 · **Generation:** 4110 · **Legacy run:** 49290031213
**Main quote time:** 2026-12-14T12:52:34.801201+00:00 · **Legacy report time:** 2026-12-14T12:53:26.309320+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00727 | 79.02 | +1.11% | 0.63x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 2 | TAO/USD | 153.2291 | 68.52 | +1.25% | 0.65x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 3 | TRUMP/USD | 0.8057 | 64.73 | -2.65% | 2.43x | MODERATE 52/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | CAP/USD | 0.129428 | 59.98 | +1.48% | 3.26x | STRONG 85/100 | HIGH 60/100 | Watch |
| 5 | ALGO/USD | 0.09453 | 59.20 | -0.69% | 7.60x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | UNI/USD | 4.0141 | 53.25 | +0.05% | 1.67x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD | 61.87 | 49.61 | -0.74% | 0.51x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRX/USD | 0.277959 | 47.06 | +0.06% | 1.71x | MODERATE 59/100 | HIGH 60/100 | Watch |
| 9 | FARTCOIN/USD | 0.0582 | 46.13 | +0.07% | 10.50x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 10 | TIA/USD | 0.2431 | 43.75 | +0.00% | 0.23x | WEAK 42/100 | VERY_HIGH 75/100 | Watch |
| 11 | HBAR/USD | 0.04749 | 41.47 | +0.32% | 1.53x | MODERATE 66/100 | HIGH 60/100 | Watch |
| 12 | CC/USD | 0.07163 | 41.41 | +0.04% | 0.58x | WEAK 41/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MOG/USD | 6.237e-08 | 83.86 | +2.11% | 2.70x | 2534 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
