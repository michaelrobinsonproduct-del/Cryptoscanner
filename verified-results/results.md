# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T12:17:44.727454+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52292714554
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1fd4ddfd791daf3f343fc82711477d7da53c8b40 (atomic ledger/results publication)
**Ledger generation:** 5668 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10504 | 72.761 | 57.429 | +2.77% | +0.07% | 5.88x | 11.4 | 2026-12-28T12:17:42.672446+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.4089 | 69.321 | 60.635 | +5.85% | +0.74% | 1.50x | 25.6 | 2026-12-28T12:17:42.672446+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | VVV/USD | 32.412 | 51.468 | 49.353 | +0.70% | +0.31% | 1.06x | 8.0 | 2026-12-28T12:17:42.672446+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 60.635 | 1.4089 | +0.74% | 1.50x |
| 2 | ALGO/USD | 57.429 | 0.10504 | +0.07% | 5.88x |
| 3 | VVV/USD | 49.353 | 32.412 | +0.31% | 1.06x |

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

- Persisted scans: 5668; predictions: 54435; observations: 3422775.
- Matured sampled outcomes across 1/6/24/48h: 166061; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52292714554 · **Generation:** 5668 · **Legacy run:** 52292714554
**Main quote time:** 2026-12-28T12:17:44.727454+00:00 · **Legacy report time:** 2026-12-28T12:18:15.893092+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10504 | 72.76 | +0.07% | 5.88x | STRONG 86/100 | HIGH 61/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.4089 | 69.32 | +0.74% | 1.50x | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 3 | VVV/USD ⭐ | 32.412 | 51.47 | +0.31% | 1.06x | STRONG 71/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00037965 | 84.30 | +3.48% | 2.82x | 2445 | STRONG 82/100 | EXTREME 99/100 | Do nothing |
| 2 | RIVER/USD ⭐ | 1.4089 | 75.69 | +0.74% | 1.50x | 3057 | STRONG 78/100 | VERY_HIGH 82/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10504 | 73.33 | +0.07% | 5.88x | 6187 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD ⭐ | 32.492 | 45.64 | +0.31% | 1.06x | 6459 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD, RIVER/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
