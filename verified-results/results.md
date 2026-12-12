# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T17:51:04.638723+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49005612780
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 058a3c1d8edad0729496903341e6986c973e2d5e (atomic ledger/results publication)
**Ledger generation:** 3924 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 13s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 727.56 | 79.393 | 64.270 | +1.48% | +0.02% | 3.66x | 2.2 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.83488 | 75.324 | 75.664 | +8.71% | +0.02% | 0.96x | 28.1 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | LTC/USD | 39.84 | 74.110 | 75.111 | +3.05% | -0.05% | 0.93x | 2.5 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | FLR/USD | 0.004309 | 66.942 | 69.517 | +7.38% | -0.21% | 0.85x | 13.9 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | LIGHTER/USD | 1.967 | 63.591 | 56.573 | +4.74% | +0.67% | 1.37x | 15.3 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | XBT/USD | 47889.5 | 63.130 | 69.260 | +2.04% | -0.06% | 0.41x | 0.0 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78427 | 61.333 | 64.014 | +1.32% | +0.05% | 0.71x | 0.4 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 57.77 | 60.780 | 59.999 | +0.84% | +0.03% | 1.06x | 1.7 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | CC/USD | 0.07063 | 57.448 | 42.235 | +1.74% | +0.04% | 9.90x | 5.7 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 10 | ETH/USD | 1463.64 | 56.140 | 62.136 | +1.02% | -0.06% | 0.43x | 0.1 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0478544 | 55.223 | 45.711 | +1.21% | +0.08% | 1.91x | 0.5 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5838 | 51.036 | 49.780 | +1.14% | +0.17% | 1.04x | 1.7 | 2026-12-12T17:50:52.104403+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 75.664 | 0.83488 | +0.02% | 0.96x |
| 2 | LTC/USD | 75.111 | 39.84 | -0.05% | 0.93x |
| 3 | FLR/USD | 69.517 | 0.004309 | -0.21% | 0.85x |
| 4 | XBT/USD | 69.260 | 47889.5 | -0.06% | 0.41x |
| 5 | ZEC/USD | 64.270 | 727.56 | +0.02% | 3.66x |
| 6 | XRP/USD | 64.014 | 0.78427 | +0.05% | 0.71x |
| 7 | ETH/USD | 62.136 | 1463.64 | -0.06% | 0.43x |
| 8 | SOL/USD | 59.999 | 57.77 | +0.03% | 1.06x |
| 9 | LIGHTER/USD | 56.573 | 1.967 | +0.67% | 1.37x |
| 10 | SUI/USD | 49.780 | 0.5838 | +0.17% | 1.04x |
| 11 | XDG/USD | 45.711 | 0.0478544 | +0.08% | 1.91x |
| 12 | CC/USD | 42.235 | 0.07063 | +0.04% | 9.90x |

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

- Persisted scans: 3924; predictions: 37325; observations: 2374609.
- Matured sampled outcomes across 1/6/24/48h: 108365; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 846 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49005612780 · **Generation:** 3924 · **Legacy run:** 49005612780
**Main quote time:** 2026-12-12T17:51:04.638723+00:00 · **Legacy report time:** 2026-12-12T17:51:57.053379+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 727.56 | 79.39 | +0.02% | 3.66x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | DGAI/USD | 0.83488 | 75.32 | +0.02% | 0.96x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 3 | LTC/USD | 39.84 | 74.11 | -0.05% | 0.93x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | FLR/USD | 0.004309 | 66.94 | -0.21% | 0.85x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 5 | LIGHTER/USD ⭐ | 1.967 | 63.59 | +0.67% | 1.37x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 6 | XBT/USD | 47889.5 | 63.13 | -0.06% | 0.41x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | XRP/USD | 0.78427 | 61.33 | +0.05% | 0.71x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 57.77 | 60.78 | +0.03% | 1.06x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | CC/USD | 0.07063 | 57.45 | +0.04% | 9.90x | STRONG 74/100 | HIGH 60/100 | Watch |
| 10 | ETH/USD | 1463.64 | 56.14 | -0.06% | 0.43x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD ⭐ | 0.0478544 | 55.22 | +0.08% | 1.91x | STRONG 73/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.5838 | 51.04 | +0.17% | 1.04x | MODERATE 51/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 1.967 | 61.89 | +0.67% | 1.37x | 1175 | STRONG 81/100 | VERY_HIGH 73/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0478544 | 59.07 | +0.08% | 1.91x | 3516 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LIGHTER/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
