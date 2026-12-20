# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T17:07:46.400395+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50653684715
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3452b622f9d015429020aebf94881fdac831e599 (atomic ledger/results publication)
**Ledger generation:** 4800 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.795 | 105.568 | 93.702 | +11.27% | -0.63% | 4.83x | 12.6 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8436 | 87.230 | 74.099 | +6.90% | -0.37% | 4.60x | 9.6 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04129 | 79.917 | 82.178 | +5.84% | +0.63% | 0.46x | 2.4 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6652 | 66.341 | 72.179 | +10.79% | -0.03% | 0.43x | 10.5 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10896 | 66.332 | 67.713 | +4.29% | -0.02% | 0.87x | 10.1 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1613 | 64.669 | 60.118 | +4.88% | +0.00% | 1.46x | 12.4 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 7 | XMR/USD | 381.47 | 56.093 | 51.310 | +0.30% | +0.87% | 1.04x | 11.5 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4865 | 42.030 | 45.884 | +1.64% | -0.56% | 0.89x | 0.7 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | LUNA/USD | 3.878e-05 | 40.029 | 45.912 | +3.06% | +0.47% | 0.18x | 12.9 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | TRUST/USD | 0.08079 | 33.953 | 34.844 | +0.91% | -0.28% | 1.05x | 16.1 | 2026-12-20T17:07:39.776386+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.702 | 31.795 | -0.63% | 4.83x |
| 2 | NIGHT/USD | 82.178 | 0.04129 | +0.63% | 0.46x |
| 3 | PIEVERSE/USD | 74.099 | 3.8436 | -0.37% | 4.60x |
| 4 | PROS/USD | 72.179 | 0.6652 | -0.03% | 0.43x |
| 5 | ALGO/USD | 67.713 | 0.10896 | -0.02% | 0.87x |
| 6 | PONS/USD | 60.118 | 0.1613 | +0.00% | 1.46x |
| 7 | XMR/USD | 51.310 | 381.47 | +0.87% | 1.04x |
| 8 | LUNA/USD | 45.912 | 3.878e-05 | +0.47% | 0.18x |
| 9 | PEARL/USD | 45.884 | 1.4865 | -0.56% | 0.89x |
| 10 | TRUST/USD | 34.844 | 0.08079 | -0.28% | 1.05x |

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

- Persisted scans: 4800; predictions: 47210; observations: 2900346.
- Matured sampled outcomes across 1/6/24/48h: 139456; gap abstentions: 45894. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50653684715 · **Generation:** 4800 · **Legacy run:** 50653684715
**Main quote time:** 2026-12-20T17:07:46.400395+00:00 · **Legacy report time:** 2026-12-20T17:08:25.427426+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.795 | 105.57 | -0.63% | 4.83x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | PIEVERSE/USD | 3.8436 | 87.23 | -0.37% | 4.60x | STRONG 74/100 | HIGH 66/100 | Watch |
| 3 | NIGHT/USD | 0.04129 | 79.92 | +0.63% | 0.46x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 4 | PROS/USD | 0.6652 | 66.34 | -0.03% | 0.43x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 5 | ALGO/USD | 0.10896 | 66.33 | -0.02% | 0.87x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | PONS/USD | 0.1613 | 64.67 | +0.00% | 1.46x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 7 | XMR/USD ⭐ | 381.47 | 56.09 | +0.87% | 1.04x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 8 | PEARL/USD | 1.4865 | 42.03 | -0.56% | 0.89x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | LUNA/USD | 3.878e-05 | 40.03 | +0.47% | 0.18x | MODERATE 45/100 | EXTREME 88/100 | Do nothing |
| 10 | TRUST/USD | 0.08079 | 33.95 | -0.28% | 1.05x | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 381.77 | 44.30 | +0.87% | 1.04x | 10826 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
