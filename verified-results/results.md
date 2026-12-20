# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T15:52:46.940403+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50645671134
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a52c2174521bfc9003d23e61fdeac9d545b46e44 (atomic ledger/results publication)
**Ledger generation:** 4795 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1623 | 71.589 | 64.694 | +5.53% | +0.12% | 1.63x | 12.3 | 2026-12-20T15:52:40.570525+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8853 | 61.360 | 72.931 | +8.06% | -0.62% | 0.15x | 12.4 | 2026-12-20T15:52:40.570525+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.10868 | 57.418 | 66.441 | +4.02% | -0.18% | 0.19x | 11.0 | 2026-12-20T15:52:40.570525+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.04013 | 55.784 | 60.146 | +2.87% | -0.57% | 0.85x | 2.5 | 2026-12-20T15:52:40.570525+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.501 | 45.376 | 48.315 | +2.63% | +0.47% | 0.47x | 12.7 | 2026-12-20T15:52:40.570525+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | RIVER/USD | 1.239 | 36.313 | 47.596 | +3.46% | -0.73% | 0.24x | 18.6 | 2026-12-20T15:52:40.570525+00:00 | Not calibrated | WEAK 18/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | VET/USD | 0.004667 | 33.835 | 37.623 | +2.30% | +0.11% | 0.57x | 21.5 | 2026-12-20T15:52:40.570525+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | BCH/USD | 184.31 | 29.667 | 34.046 | +0.33% | +0.06% | 0.53x | 3.3 | 2026-12-20T15:52:40.570525+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PIEVERSE/USD | 72.931 | 3.8853 | -0.62% | 0.15x |
| 2 | ALGO/USD | 66.441 | 0.10868 | -0.18% | 0.19x |
| 3 | PONS/USD | 64.694 | 0.1623 | +0.12% | 1.63x |
| 4 | NIGHT/USD | 60.146 | 0.04013 | -0.57% | 0.85x |
| 5 | PEARL/USD | 48.315 | 1.501 | +0.47% | 0.47x |
| 6 | RIVER/USD | 47.596 | 1.239 | -0.73% | 0.24x |
| 7 | VET/USD | 37.623 | 0.004667 | +0.11% | 0.57x |
| 8 | BCH/USD | 34.046 | 184.31 | +0.06% | 0.53x |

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

- Persisted scans: 4795; predictions: 47162; observations: 2897331.
- Matured sampled outcomes across 1/6/24/48h: 139293; gap abstentions: 45834. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50645671134 · **Generation:** 4795 · **Legacy run:** 50645671134
**Main quote time:** 2026-12-20T15:52:46.940403+00:00 · **Legacy report time:** 2026-12-20T15:53:23.058524+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1623 | 71.59 | +0.12% | 1.63x | STRONG 76/100 | HIGH 66/100 | Watch |
| 2 | PIEVERSE/USD | 3.8853 | 61.36 | -0.62% | 0.15x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 3 | ALGO/USD | 0.10868 | 57.42 | -0.18% | 0.19x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | NIGHT/USD | 0.04013 | 55.78 | -0.57% | 0.85x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 5 | PEARL/USD | 1.501 | 45.38 | +0.47% | 0.47x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 6 | RIVER/USD | 1.239 | 36.31 | -0.73% | 0.24x | WEAK 18/100 | EXTREME 87/100 | Do nothing |
| 7 | VET/USD | 0.004667 | 33.84 | +0.11% | 0.57x | WEAK 27/100 | EXTREME 87/100 | Do nothing |
| 8 | BCH/USD | 184.31 | 29.67 | +0.06% | 0.53x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1626 | 74.19 | +0.12% | 1.63x | 4825 | MODERATE 67/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
