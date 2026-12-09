# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T03:23:24.710074+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48220002927
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** de2ad8311488649820abb798787adc07494cf56c (atomic ledger/results publication)
**Ledger generation:** 3490 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04212 | 54.122 | 57.050 | +4.59% | +0.48% | 0.47x | 16.6 | 2026-12-09T03:23:21.311262+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 2 | XAUT/USD | 3749.6 | 51.616 | 35.185 | +0.50% | +0.29% | 3.06x | 0.3 | 2026-12-09T03:23:21.311262+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 3 | AUD/USD | 0.65936 | 48.583 | 46.601 | +0.30% | +0.00% | 1.20x | 1.4 | 2026-12-09T03:23:21.311262+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PONS/USD | 0.112 | 47.060 | 51.950 | +3.61% | +0.27% | 0.38x | 8.9 | 2026-12-09T03:23:21.311262+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | W/USD | 0.007125 | 38.455 | 29.773 | +1.15% | +0.54% | 1.60x | 18.3 | 2026-12-09T03:23:21.311262+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 57.050 | 0.04212 | +0.48% | 0.47x |
| 2 | PONS/USD | 51.950 | 0.112 | +0.27% | 0.38x |
| 3 | AUD/USD | 46.601 | 0.65936 | +0.00% | 1.20x |
| 4 | XAUT/USD | 35.185 | 3749.6 | +0.29% | 3.06x |
| 5 | W/USD | 29.773 | 0.007125 | +0.54% | 1.60x |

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

- Persisted scans: 3490; predictions: 32716; observations: 2115727.
- Matured sampled outcomes across 1/6/24/48h: 92570; gap abstentions: 35341. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48220002927 · **Generation:** 3490 · **Legacy run:** 48220002927
**Main quote time:** 2026-12-09T03:23:24.710074+00:00 · **Legacy report time:** 2026-12-09T03:23:49.491860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04212 | 54.12 | +0.48% | 0.47x | MODERATE 52/100 | VERY_HIGH 81/100 | Watch |
| 2 | XAUT/USD ⭐ | 3749.6 | 51.62 | +0.29% | 3.06x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 3 | AUD/USD | 0.65936 | 48.58 | +0.00% | 1.20x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 4 | PONS/USD | 0.112 | 47.06 | +0.27% | 0.38x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 5 | W/USD ⭐ | 0.007125 | 38.45 | +0.54% | 1.60x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAT/USD | 0.002528 | 63.51 | +0.71% | 1.26x | 1403 | MODERATE 57/100 | VERY_HIGH 79/100 | Watch |
| 2 | XAUT/USD ⭐ | 3744.8 | 42.94 | +0.29% | 3.06x | 1687 | STRONG 86/100 | HIGH 60/100 | Consider small entry |
| 3 | W/USD ⭐ | 0.007125 | 32.28 | +0.54% | 1.60x | 1675 | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** XAUT/USD, W/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
