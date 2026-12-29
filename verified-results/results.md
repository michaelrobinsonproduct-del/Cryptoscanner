# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T00:37:45.221755+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52417978070
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 65a92e8c39d6a31996f7f55618dc8e57a812535b (atomic ledger/results publication)
**Ledger generation:** 5731 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.14 | 62.504 | 56.613 | +0.33% | +0.44% | 1.37x | 1.4 | 2026-12-29T00:37:40.245743+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 36.876 | 59.906 | 50.342 | +0.44% | +0.83% | 1.54x | 15.4 | 2026-12-29T00:37:40.245743+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.773 | 47.614 | 34.045 | +0.77% | -0.29% | 3.28x | 7.8 | 2026-12-29T00:37:40.245743+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72321 | 46.835 | 43.431 | +0.71% | +0.65% | 1.02x | 10.4 | 2026-12-29T00:37:40.245743+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10725 | 31.613 | 39.056 | +0.60% | +0.34% | 0.09x | 12.1 | 2026-12-29T00:37:40.245743+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 56.613 | 69.14 | +0.44% | 1.37x |
| 2 | VVV/USD | 50.342 | 36.876 | +0.83% | 1.54x |
| 3 | DGAI/USD | 43.431 | 0.72321 | +0.65% | 1.02x |
| 4 | ALGO/USD | 39.056 | 0.10725 | +0.34% | 0.09x |
| 5 | TRUMP/USD | 34.045 | 0.773 | -0.29% | 3.28x |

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

- Persisted scans: 5731; predictions: 54909; observations: 3460877.
- Matured sampled outcomes across 1/6/24/48h: 167621; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52417978070 · **Generation:** 5731 · **Legacy run:** 52417978070
**Main quote time:** 2026-12-29T00:37:45.221755+00:00 · **Legacy report time:** 2026-12-29T00:38:16.053479+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.14 | 62.50 | +0.44% | 1.37x | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 36.876 | 59.91 | +0.83% | 1.54x | STRONG 80/100 | HIGH 61/100 | Consider small entry |
| 3 | TRUMP/USD | 0.773 | 47.61 | -0.29% | 3.28x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.72321 | 46.83 | +0.65% | 1.02x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 5 | ALGO/USD | 0.10725 | 31.61 | +0.34% | 0.09x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.12 | 55.56 | +0.44% | 1.37x | 10810 | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 37.008 | 51.20 | +0.83% | 1.54x | 13535 | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 3 | DGAI/USD ⭐ | 0.72207 | 38.79 | +0.65% | 1.02x | 42264 | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 4 | BCH/USD | 184.03 | 25.07 | +0.18% | 1.29x | 1776 | WEAK 38/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, VVV/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
