# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T20:08:34.931586+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47191979433
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5bb1743b12a32d0ad7593c7d2eaf4cc9fe0e868e (atomic ledger/results publication)
**Ledger generation:** 2903 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05008 | 76.016 | 83.138 | +5.03% | -0.64% | 0.61x | 10.0 | 2026-12-03T20:08:30.746434+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PAXG/USD | 3736.13 | 72.118 | 74.937 | +2.94% | -0.11% | 0.77x | 1.3 | 2026-12-03T20:08:30.746434+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2642 | 69.529 | 80.041 | +3.91% | -1.52% | 0.71x | 4.6 | 2026-12-03T20:08:30.746434+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | XPL/USD | 0.04596 | 58.958 | 38.364 | +1.12% | +1.12% | 12.53x | 6.5 | 2026-12-03T20:08:30.746434+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8047 | 58.914 | 61.985 | +3.75% | -0.17% | 0.78x | 9.9 | 2026-12-03T20:08:30.746434+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | XAUT/USD | 3734.5 | 58.505 | 64.111 | +2.82% | -0.06% | 0.47x | 0.3 | 2026-12-03T20:08:30.746434+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | INJ/USD | 6.083 | 49.053 | 58.427 | +0.98% | -0.81% | 0.47x | 6.6 | 2026-12-03T20:08:30.746434+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SHX/USD | 0.003349 | 47.863 | 52.587 | +4.66% | -0.12% | 0.59x | 23.9 | 2026-12-03T20:08:30.746434+00:00 | Not calibrated | WEAK 19/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 83.138 | 0.05008 | -0.64% | 0.61x |
| 2 | NEAR/USD | 80.041 | 3.2642 | -1.52% | 0.71x |
| 3 | PAXG/USD | 74.937 | 3736.13 | -0.11% | 0.77x |
| 4 | XAUT/USD | 64.111 | 3734.5 | -0.06% | 0.47x |
| 5 | TRUMP/USD | 61.985 | 0.8047 | -0.17% | 0.78x |
| 6 | INJ/USD | 58.427 | 6.083 | -0.81% | 0.47x |
| 7 | SHX/USD | 52.587 | 0.003349 | -0.12% | 0.59x |
| 8 | XPL/USD | 38.364 | 0.04596 | +1.12% | 12.53x |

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

- Persisted scans: 2903; predictions: 26524; observations: 1760888.
- Matured sampled outcomes across 1/6/24/48h: 73270; gap abstentions: 28215. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47191979433 · **Generation:** 2903 · **Legacy run:** 47191979433
**Main quote time:** 2026-12-03T20:08:34.931586+00:00 · **Legacy report time:** 2026-12-03T20:09:16.518389+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05008 | 76.02 | -0.64% | 0.61x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 2 | PAXG/USD | 3736.13 | 72.12 | -0.11% | 0.77x | WEAK 41/100 | HIGH 68/100 | Watch |
| 3 | NEAR/USD | 3.2642 | 69.53 | -1.52% | 0.71x | WEAK 40/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | XPL/USD ⭐ | 0.04596 | 58.96 | +1.12% | 12.53x | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 5 | TRUMP/USD | 0.8047 | 58.91 | -0.17% | 0.78x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | XAUT/USD | 3734.5 | 58.50 | -0.06% | 0.47x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | INJ/USD | 6.083 | 49.05 | -0.81% | 0.47x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SHX/USD | 0.003349 | 47.86 | -0.12% | 0.59x | WEAK 19/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.5123 | 89.63 | +4.40% | 2.06x | 18446 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | TRIA/USD | 0.00257 | 73.30 | +0.43% | 1.37x | 3017 | MODERATE 67/100 | EXTREME 89/100 | Do nothing |
| 3 | XPL/USD ⭐ | 0.04596 | 55.38 | +1.12% | 12.53x | 5941 | STRONG 93/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
