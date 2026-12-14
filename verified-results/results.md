# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T09:26:34.670985+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49253829179
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3047766a8f76a7c0b4f0ec052d9111a60f3df9a5 (atomic ledger/results publication)
**Ledger generation:** 4092 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00741 | 76.333 | 76.638 | +9.62% | +0.00% | 0.97x | 13.6 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TRX/USD | 0.278 | 54.991 | 39.064 | +0.65% | +0.19% | 4.64x | 0.0 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 3 | STRK/USD | 0.03966 | 46.638 | 47.449 | +3.25% | +1.22% | 0.31x | 25.3 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | UNI/USD | 4.0164 | 43.911 | 46.165 | +1.53% | +0.35% | 0.60x | 5.5 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.85729 | 43.767 | 42.695 | +1.04% | +0.05% | 1.08x | 17.5 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09459 | 42.712 | 50.371 | +1.76% | +0.25% | 0.11x | 5.3 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CC/USD | 0.07136 | 41.560 | 40.631 | +1.75% | +0.62% | 0.78x | 8.4 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 8 | TIA/USD | 0.2398 | 41.133 | 43.525 | +1.91% | -0.04% | 0.78x | 4.2 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | XDC/USD | 0.0247 | 40.659 | 48.019 | +3.22% | +0.32% | 0.10x | 12.2 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5579 | 26.440 | 33.636 | +0.29% | +0.13% | 0.22x | 1.8 | 2026-12-14T09:26:25.737629+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.638 | 0.00741 | +0.00% | 0.97x |
| 2 | ALGO/USD | 50.371 | 0.09459 | +0.25% | 0.11x |
| 3 | XDC/USD | 48.019 | 0.0247 | +0.32% | 0.10x |
| 4 | STRK/USD | 47.449 | 0.03966 | +1.22% | 0.31x |
| 5 | UNI/USD | 46.165 | 4.0164 | +0.35% | 0.60x |
| 6 | TIA/USD | 43.525 | 0.2398 | -0.04% | 0.78x |
| 7 | DGAI/USD | 42.695 | 0.85729 | +0.05% | 1.08x |
| 8 | CC/USD | 40.631 | 0.07136 | +0.62% | 0.78x |
| 9 | TRX/USD | 39.064 | 0.278 | +0.19% | 4.64x |
| 10 | DOT/USD | 33.636 | 0.5579 | +0.13% | 0.22x |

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

- Persisted scans: 4092; predictions: 39289; observations: 2475740.
- Matured sampled outcomes across 1/6/24/48h: 116492; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49253829179 · **Generation:** 4092 · **Legacy run:** 49253829179
**Main quote time:** 2026-12-14T09:26:34.670985+00:00 · **Legacy report time:** 2026-12-14T09:27:14.246399+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00741 | 76.33 | +0.00% | 0.97x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 2 | TRX/USD | 0.278 | 54.99 | +0.19% | 4.64x | STRONG 72/100 | HIGH 60/100 | Watch |
| 3 | STRK/USD | 0.03966 | 46.64 | +1.22% | 0.31x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 4 | UNI/USD | 4.0164 | 43.91 | +0.35% | 0.60x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 5 | DGAI/USD | 0.85729 | 43.77 | +0.05% | 1.08x | WEAK 42/100 | HIGH 68/100 | Watch |
| 6 | ALGO/USD | 0.09459 | 42.71 | +0.25% | 0.11x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | CC/USD | 0.07136 | 41.56 | +0.62% | 0.78x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 8 | TIA/USD | 0.2398 | 41.13 | -0.04% | 0.78x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | XDC/USD | 0.0247 | 40.66 | +0.32% | 0.10x | MODERATE 45/100 | EXTREME 88/100 | Do nothing |
| 10 | DOT/USD | 0.5579 | 26.44 | +0.13% | 0.22x | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
