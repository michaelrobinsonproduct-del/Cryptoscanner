# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T03:17:30.200595+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49453382277
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5ec676a7d9b762d8e6a31ab2224f5b71b26950b6 (atomic ledger/results publication)
**Ledger generation:** 4197 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0077 | 90.476 | 77.406 | +5.91% | -0.39% | 2.63x | 13.0 | 2026-12-15T03:17:24.129087+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09229 | 50.053 | 49.943 | +1.42% | +1.02% | 0.50x | 7.6 | 2026-12-15T03:17:24.129087+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | QNT/USD | 112.56 | 45.297 | 48.249 | +1.23% | -1.02% | 1.21x | 6.2 | 2026-12-15T03:17:24.129087+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 4 | TRX/USD | 0.279142 | 30.937 | 39.862 | +0.32% | -0.02% | 0.12x | 2.9 | 2026-12-15T03:17:24.129087+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | XAUT/USD | 3677.9 | 29.785 | 38.648 | +0.85% | +0.12% | 0.05x | 0.5 | 2026-12-15T03:17:24.129087+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | TIA/USD | 0.2271 | 29.763 | 32.537 | +0.66% | +1.16% | 0.14x | 8.8 | 2026-12-15T03:17:24.129087+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | BILL/USD | 0.003519 | 25.728 | 27.599 | +0.57% | +0.31% | 0.66x | 14.2 | 2026-12-15T03:17:24.129087+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.406 | 0.0077 | -0.39% | 2.63x |
| 2 | ALGO/USD | 49.943 | 0.09229 | +1.02% | 0.50x |
| 3 | QNT/USD | 48.249 | 112.56 | -1.02% | 1.21x |
| 4 | TRX/USD | 39.862 | 0.279142 | -0.02% | 0.12x |
| 5 | XAUT/USD | 38.648 | 3677.9 | +0.12% | 0.05x |
| 6 | TIA/USD | 32.537 | 0.2271 | +1.16% | 0.14x |
| 7 | BILL/USD | 27.599 | 0.003519 | +0.31% | 0.66x |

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

- Persisted scans: 4197; predictions: 40308; observations: 2538940.
- Matured sampled outcomes across 1/6/24/48h: 120330; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49453382277 · **Generation:** 4197 · **Legacy run:** 49453382277
**Main quote time:** 2026-12-15T03:17:30.200595+00:00 · **Legacy report time:** 2026-12-15T03:17:54.685750+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0077 | 90.48 | -0.39% | 2.63x | STRONG 70/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD | 0.09229 | 50.05 | +1.02% | 0.50x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 3 | QNT/USD | 112.56 | 45.30 | -1.02% | 1.21x | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing |
| 4 | TRX/USD | 0.279142 | 30.94 | -0.02% | 0.12x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | XAUT/USD | 3677.9 | 29.79 | +0.12% | 0.05x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 6 | TIA/USD | 0.2271 | 29.76 | +1.16% | 0.14x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 7 | BILL/USD | 0.003519 | 25.73 | +0.31% | 0.66x | WEAK 38/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 353.65 | 49.59 | +1.04% | 3.09x | 10814 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
