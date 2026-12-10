# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T09:49:05.650445+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48517683949
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce875e342d45c3c810e18780b38cde446170d2d5 (atomic ledger/results publication)
**Ledger generation:** 3660 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 599; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.109 | 69.287 | 53.908 | +1.02% | +0.08% | 3.75x | 9.6 | 2026-12-10T09:49:00.411807+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XDC/USD | 0.02466 | 56.839 | 44.265 | +3.05% | -0.49% | 3.99x | 20.3 | 2026-12-10T09:49:00.411807+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | FIGHT/USD | 0.02878 | 52.050 | 43.633 | +3.97% | -1.32% | 3.10x | 38.3 | 2026-12-10T09:49:00.411807+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | DOT/USD | 0.5433 | 45.587 | 51.978 | +0.89% | -0.11% | 0.42x | 5.5 | 2026-12-10T09:49:00.411807+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | FET/USD | 0.0882 | 38.473 | 43.227 | +1.50% | -0.23% | 0.64x | 22.7 | 2026-12-10T09:49:00.411807+00:00 | Not calibrated | WEAK 14/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | POL/USD | 0.06289 | 28.334 | 34.854 | +0.66% | +0.38% | 0.16x | 6.4 | 2026-12-10T09:49:00.411807+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4608 | 27.360 | 34.557 | +1.54% | +0.19% | 0.19x | 17.8 | 2026-12-10T09:49:00.411807+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | STRN/USD | 0.1142 | 26.671 | 32.570 | +0.26% | -0.67% | 0.74x | 41.2 | 2026-12-10T09:49:00.411807+00:00 | Not calibrated | WEAK 3/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 53.908 | 25.109 | +0.08% | 3.75x |
| 2 | DOT/USD | 51.978 | 0.5433 | -0.11% | 0.42x |
| 3 | XDC/USD | 44.265 | 0.02466 | -0.49% | 3.99x |
| 4 | FIGHT/USD | 43.633 | 0.02878 | -1.32% | 3.10x |
| 5 | FET/USD | 43.227 | 0.0882 | -0.23% | 0.64x |
| 6 | POL/USD | 34.854 | 0.06289 | +0.38% | 0.16x |
| 7 | PEARL/USD | 34.557 | 1.4608 | +0.19% | 0.19x |
| 8 | STRN/USD | 32.570 | 0.1142 | -0.67% | 0.74x |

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

- Persisted scans: 3660; predictions: 34407; observations: 2217253.
- Matured sampled outcomes across 1/6/24/48h: 96912; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48517683949 · **Generation:** 3660 · **Legacy run:** 48517683949
**Main quote time:** 2026-12-10T09:49:05.650445+00:00 · **Legacy report time:** 2026-12-10T09:49:41.406197+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.109 | 69.29 | +0.08% | 3.75x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | XDC/USD | 0.02466 | 56.84 | -0.49% | 3.99x | MODERATE 48/100 | VERY_HIGH 78/100 | Watch |
| 3 | FIGHT/USD | 0.02878 | 52.05 | -1.32% | 3.10x | WEAK 41/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | DOT/USD | 0.5433 | 45.59 | -0.11% | 0.42x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | FET/USD | 0.0882 | 38.47 | -0.23% | 0.64x | WEAK 14/100 | EXTREME 88/100 | Do nothing |
| 6 | POL/USD | 0.06289 | 28.33 | +0.38% | 0.16x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |
| 7 | PEARL/USD | 1.4608 | 27.36 | +0.19% | 0.19x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | STRN/USD | 0.1142 | 26.67 | -0.67% | 0.74x | WEAK 3/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.109 | 56.88 | +0.08% | 3.75x | 10959 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
