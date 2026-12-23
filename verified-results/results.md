# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T22:45:20.599756+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51455345218
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce83b1cc3de11beaee2cf861eb8e306503c8673b (atomic ledger/results publication)
**Ledger generation:** 5205 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 32.343 | 77.204 | 87.814 | +9.41% | -0.91% | 0.39x | 10.2 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002779 | 75.093 | 76.302 | +5.79% | -0.32% | 1.04x | 10.8 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | JTO/USD | 0.15991 | 66.780 | 72.091 | +8.53% | +0.36% | 0.29x | 11.3 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1266 | 63.955 | 68.564 | +4.11% | -0.47% | 0.77x | 7.9 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TRX/USD | 0.284236 | 57.773 | 43.173 | +0.45% | -0.08% | 20.51x | 1.2 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | MON/USD | 0.00836 | 56.434 | 64.353 | +4.63% | -0.95% | 0.68x | 12.0 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | TAO/USD | 168.614 | 48.764 | 56.746 | +0.78% | -0.97% | 0.69x | 7.4 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ONDO/USD | 0.16172 | 47.527 | 57.031 | +3.12% | -0.54% | 0.32x | 9.3 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | VIRTUAL/USD | 0.309 | 47.264 | 58.967 | +4.50% | -0.80% | 0.23x | 9.7 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | XPL/USD | 0.02497 | 38.513 | 51.718 | +3.18% | -1.15% | 0.25x | 4.0 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | WEAK 24/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | XTEN/USD | 0.1676 | 35.542 | 18.144 | +0.36% | +0.48% | 46.41x | 30.1 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | SKY/USD | 0.04488 | 28.125 | 35.789 | +0.61% | -0.42% | 0.44x | 6.7 | 2026-12-23T22:45:12.570534+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 87.814 | 32.343 | -0.91% | 0.39x |
| 2 | PUMP/USD | 76.302 | 0.002779 | -0.32% | 1.04x |
| 3 | JTO/USD | 72.091 | 0.15991 | +0.36% | 0.29x |
| 4 | ENA/USD | 68.564 | 0.1266 | -0.47% | 0.77x |
| 5 | MON/USD | 64.353 | 0.00836 | -0.95% | 0.68x |
| 6 | VIRTUAL/USD | 58.967 | 0.309 | -0.80% | 0.23x |
| 7 | ONDO/USD | 57.031 | 0.16172 | -0.54% | 0.32x |
| 8 | TAO/USD | 56.746 | 168.614 | -0.97% | 0.69x |
| 9 | XPL/USD | 51.718 | 0.02497 | -1.15% | 0.25x |
| 10 | TRX/USD | 43.173 | 0.284236 | -0.08% | 20.51x |
| 11 | SKY/USD | 35.789 | 0.04488 | -0.42% | 0.44x |
| 12 | XTEN/USD | 18.144 | 0.1676 | +0.48% | 46.41x |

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

- Persisted scans: 5205; predictions: 50301; observations: 3143457.
- Matured sampled outcomes across 1/6/24/48h: 148327; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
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

**Writer:** 51455345218 · **Generation:** 5205 · **Legacy run:** 51455345218
**Main quote time:** 2026-12-23T22:45:20.599756+00:00 · **Legacy report time:** 2026-12-23T22:46:20.424660+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 32.343 | 77.20 | -0.91% | 0.39x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 2 | PUMP/USD | 0.002779 | 75.09 | -0.32% | 1.04x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 3 | JTO/USD | 0.15991 | 66.78 | +0.36% | 0.29x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 4 | ENA/USD | 0.1266 | 63.95 | -0.47% | 0.77x | WEAK 37/100 | HIGH 68/100 | Watch |
| 5 | TRX/USD | 0.284236 | 57.77 | -0.08% | 20.51x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | MON/USD | 0.00836 | 56.43 | -0.95% | 0.68x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | TAO/USD | 168.614 | 48.76 | -0.97% | 0.69x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ONDO/USD | 0.16172 | 47.53 | -0.54% | 0.32x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | VIRTUAL/USD | 0.309 | 47.26 | -0.80% | 0.23x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | XPL/USD | 0.02497 | 38.51 | -1.15% | 0.25x | WEAK 24/100 | EXTREME 92/100 | Do nothing |
| 11 | XTEN/USD | 0.1676 | 35.54 | +0.48% | 46.41x | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 12 | SKY/USD | 0.04488 | 28.12 | -0.42% | 0.44x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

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
