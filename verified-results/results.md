# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T07:29:07.731853+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48495387037
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d227b1fb8599a81657ae3c2d72a7f6bebec5477d (atomic ledger/results publication)
**Ledger generation:** 3647 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02509 | 80.431 | 60.792 | +4.85% | +0.93% | 5.05x | 12.0 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | STRONG 90/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | STRN/USD | 0.11886 | 78.756 | 76.891 | +4.35% | -0.10% | 1.24x | 5.1 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TAO/USD | 152.8275 | 75.286 | 65.079 | +1.80% | -0.38% | 2.21x | 5.0 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 36.13 | 68.937 | 58.100 | +0.64% | -0.66% | 2.41x | 2.8 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 25.526 | 57.714 | 65.408 | +2.70% | -0.24% | 0.35x | 8.3 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TRUST/USD | 0.07954 | 56.044 | 53.799 | +3.43% | +1.56% | 0.45x | 22.7 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5518 | 53.631 | 65.240 | +2.47% | -0.72% | 0.20x | 1.8 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | APE/USD | 0.04888 | 50.273 | 33.999 | +0.49% | +1.24% | 2.01x | 2.0 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 9 | MORPHO/USD | 1.2919 | 48.607 | 34.589 | +0.72% | -0.20% | 2.72x | 4.5 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.0491 | 43.179 | 41.122 | +0.55% | -0.39% | 1.40x | 4.1 | 2026-12-10T07:28:58.930253+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRN/USD | 76.891 | 0.11886 | -0.10% | 1.24x |
| 2 | VVV/USD | 65.408 | 25.526 | -0.24% | 0.35x |
| 3 | DOT/USD | 65.240 | 0.5518 | -0.72% | 0.20x |
| 4 | TAO/USD | 65.079 | 152.8275 | -0.38% | 2.21x |
| 5 | XDC/USD | 60.792 | 0.02509 | +0.93% | 5.05x |
| 6 | LTC/USD | 58.100 | 36.13 | -0.66% | 2.41x |
| 7 | TRUST/USD | 53.799 | 0.07954 | +1.56% | 0.45x |
| 8 | HBAR/USD | 41.122 | 0.0491 | -0.39% | 1.40x |
| 9 | MORPHO/USD | 34.589 | 1.2919 | -0.20% | 2.72x |
| 10 | APE/USD | 33.999 | 0.04888 | +1.24% | 2.01x |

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

- Persisted scans: 3647; predictions: 34314; observations: 2209472.
- Matured sampled outcomes across 1/6/24/48h: 96598; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48495387037 · **Generation:** 3647 · **Legacy run:** 48495387037
**Main quote time:** 2026-12-10T07:29:07.731853+00:00 · **Legacy report time:** 2026-12-10T07:29:44.288653+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02509 | 80.43 | +0.93% | 5.05x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | STRN/USD | 0.11886 | 78.76 | -0.10% | 1.24x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | TAO/USD | 152.8275 | 75.29 | -0.38% | 2.21x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 36.13 | 68.94 | -0.66% | 2.41x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 25.526 | 57.71 | -0.24% | 0.35x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TRUST/USD | 0.07954 | 56.04 | +1.56% | 0.45x | MODERATE 48/100 | VERY_HIGH 82/100 | Watch |
| 7 | DOT/USD | 0.5518 | 53.63 | -0.72% | 0.20x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | APE/USD | 0.04888 | 50.27 | +1.24% | 2.01x | STRONG 80/100 | HIGH 67/100 | Watch |
| 9 | MORPHO/USD | 1.2919 | 48.61 | -0.20% | 2.72x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 10 | HBAR/USD | 0.0491 | 43.18 | -0.39% | 1.40x | WEAK 42/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02509 | 82.49 | +0.93% | 5.05x | 3688 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | NIL/USD | 0.0415 | 67.87 | +0.49% | 1.34x | 2787 | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
