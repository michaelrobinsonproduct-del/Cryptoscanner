# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T07:51:38.302398+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52076812675
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 55f2d0c96a751856e074ab350e9f139954e9edf4 (atomic ledger/results publication)
**Ledger generation:** 5552 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06494 | 81.466 | 77.977 | +6.44% | -0.15% | 1.43x | 10.8 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ZEC/USD | 810.63 | 76.732 | 60.842 | +0.87% | +0.18% | 3.40x | 0.5 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10721 | 60.459 | 45.738 | +0.99% | -0.06% | 3.59x | 4.7 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 49492.6 | 57.943 | 57.752 | +0.39% | +0.07% | 0.98x | 0.0 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XLM/USD | 0.115875 | 56.831 | 39.761 | +0.33% | +0.41% | 3.64x | 6.4 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1588.57 | 56.720 | 59.604 | +0.66% | +0.25% | 0.59x | 0.1 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03919 | 53.932 | 53.767 | +2.22% | +0.49% | 0.77x | 2.6 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 60.2 | 52.833 | 57.440 | +0.47% | +0.12% | 0.48x | 1.7 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ADA/USD | 0.127429 | 52.227 | 36.551 | +0.34% | +0.14% | 3.36x | 6.0 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.70132 | 50.455 | 47.552 | +1.77% | +0.44% | 1.07x | 16.3 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 11 | CC/USD | 0.09163 | 48.885 | 41.430 | +1.50% | +0.48% | 1.50x | 6.5 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 12 | RIVER/USD | 1.2459 | 48.231 | 48.654 | +2.97% | +0.31% | 0.80x | 8.8 | 2026-12-27T07:51:32.499099+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 77.977 | 0.06494 | -0.15% | 1.43x |
| 2 | ZEC/USD | 60.842 | 810.63 | +0.18% | 3.40x |
| 3 | ETH/USD | 59.604 | 1588.57 | +0.25% | 0.59x |
| 4 | XBT/USD | 57.752 | 49492.6 | +0.07% | 0.98x |
| 5 | SOL/USD | 57.440 | 60.2 | +0.12% | 0.48x |
| 6 | NIGHT/USD | 53.767 | 0.03919 | +0.49% | 0.77x |
| 7 | RIVER/USD | 48.654 | 1.2459 | +0.31% | 0.80x |
| 8 | DGAI/USD | 47.552 | 0.70132 | +0.44% | 1.07x |
| 9 | ALGO/USD | 45.738 | 0.10721 | -0.06% | 3.59x |
| 10 | CC/USD | 41.430 | 0.09163 | +0.48% | 1.50x |
| 11 | XLM/USD | 39.761 | 0.115875 | +0.41% | 3.64x |
| 12 | ADA/USD | 36.551 | 0.127429 | +0.14% | 3.36x |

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

- Persisted scans: 5552; predictions: 53500; observations: 3352703.
- Matured sampled outcomes across 1/6/24/48h: 162226; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52076812675 · **Generation:** 5552 · **Legacy run:** 52076812675
**Main quote time:** 2026-12-27T07:51:38.302398+00:00 · **Legacy report time:** 2026-12-27T07:52:09.519327+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06494 | 81.47 | -0.15% | 1.43x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 2 | ZEC/USD ⭐ | 810.63 | 76.73 | +0.18% | 3.40x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD | 0.10721 | 60.46 | -0.06% | 3.59x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 49492.6 | 57.94 | +0.07% | 0.98x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 5 | XLM/USD | 0.115875 | 56.83 | +0.41% | 3.64x | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1588.57 | 56.72 | +0.25% | 0.59x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD | 0.03919 | 53.93 | +0.49% | 0.77x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 60.2 | 52.83 | +0.12% | 0.48x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | ADA/USD | 0.127429 | 52.23 | +0.14% | 3.36x | STRONG 71/100 | HIGH 55/100 | Watch |
| 10 | DGAI/USD ⭐ | 0.70132 | 50.45 | +0.44% | 1.07x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 11 | CC/USD | 0.09163 | 48.89 | +0.48% | 1.50x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 12 | RIVER/USD | 1.2459 | 48.23 | +0.31% | 0.80x | MODERATE 54/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 810.63 | 59.62 | +0.18% | 3.40x | 14135 | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.701 | 52.29 | +0.44% | 1.07x | 36675 | MODERATE 66/100 | HIGH 68/100 | Watch |

**Same-run overlap:** ZEC/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
