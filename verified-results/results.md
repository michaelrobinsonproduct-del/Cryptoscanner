# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T03:01:10.224691+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52212899987
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 63102a8562e17ffb2280524d72eafbd46ffaff19 (atomic ledger/results publication)
**Ledger generation:** 5630 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 6.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04445 | 51.798 | 36.347 | +0.91% | +0.09% | 45.69x | 4.5 | 2026-12-28T03:01:08.627288+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 2 | VVV/USD | 32.382 | 48.250 | 46.591 | +0.61% | +0.10% | 1.12x | 2.2 | 2026-12-28T03:01:08.627288+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.71508 | 43.097 | 40.923 | +0.30% | +0.39% | 1.02x | 8.5 | 2026-12-28T03:01:08.627288+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.3437 | 11.815 | 23.637 | +0.95% | -1.65% | 0.64x | 31.3 | 2026-12-28T03:01:08.627288+00:00 | Not calibrated | WEAK 1/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 46.591 | 32.382 | +0.10% | 1.12x |
| 2 | DGAI/USD | 40.923 | 0.71508 | +0.39% | 1.02x |
| 3 | SKY/USD | 36.347 | 0.04445 | +0.09% | 45.69x |
| 4 | RIVER/USD | 23.637 | 1.3437 | -1.65% | 0.64x |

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

- Persisted scans: 5630; predictions: 54308; observations: 3399815.
- Matured sampled outcomes across 1/6/24/48h: 165150; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52212899987 · **Generation:** 5630 · **Legacy run:** 52212899987
**Main quote time:** 2026-12-28T03:01:10.224691+00:00 · **Legacy report time:** 2026-12-28T03:01:33.666373+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04445 | 51.80 | +0.09% | 45.69x | STRONG 81/100 | HIGH 60/100 | Watch |
| 2 | VVV/USD ⭐ | 32.382 | 48.25 | +0.10% | 1.12x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.71508 | 43.10 | +0.39% | 1.02x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | RIVER/USD | 1.3437 | 11.81 | -1.65% | 0.64x | WEAK 1/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04441 | 47.42 | +0.09% | 45.69x | 2918 | STRONG 79/100 | HIGH 60/100 | Watch |
| 2 | VVV/USD ⭐ | 32.405 | 38.97 | +0.10% | 1.12x | 5666 | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.71502 | 35.38 | +0.39% | 1.02x | 41076 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SKY/USD, VVV/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
