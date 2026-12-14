# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T12:12:33.886094+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49282868808
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c8a99c3f74580b7d64554846a4fdebe83e26c11c (atomic ledger/results publication)
**Ledger generation:** 4106 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00726 | 89.711 | 77.034 | +7.40% | +1.40% | 1.57x | 13.8 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.8204 | 65.706 | 66.188 | +11.97% | -3.10% | 3.15x | 23.2 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | MORPHO/USD | 1.36099 | 63.208 | 54.848 | +3.85% | -0.15% | 1.91x | 6.5 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | TIA/USD | 0.2419 | 59.540 | 47.840 | +2.80% | -0.21% | 2.27x | 8.3 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 5 | MOG/USD | 5.883e-08 | 54.617 | 60.624 | +6.54% | -3.06% | 1.93x | 33.6 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 61.76 | 52.317 | 56.912 | +0.50% | -0.53% | 0.81x | 3.2 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | TAO/USD | 150.3513 | 50.331 | 52.525 | +1.40% | -0.06% | 0.81x | 9.0 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.0718 | 38.935 | 46.372 | +2.38% | -0.26% | 0.39x | 7.0 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | UNI/USD | 3.9883 | 38.459 | 42.309 | +0.82% | -0.45% | 0.84x | 4.5 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | ALGO/USD | 0.0947 | 37.505 | 48.315 | +1.88% | -0.21% | 0.02x | 10.6 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.278124 | 32.370 | 39.709 | +0.70% | +0.03% | 0.25x | 0.7 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04738 | 30.180 | 32.899 | +0.36% | -0.19% | 0.82x | 4.2 | 2026-12-14T12:12:27.119616+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.034 | 0.00726 | +1.40% | 1.57x |
| 2 | TRUMP/USD | 66.188 | 0.8204 | -3.10% | 3.15x |
| 3 | MOG/USD | 60.624 | 5.883e-08 | -3.06% | 1.93x |
| 4 | HYPE/USD | 56.912 | 61.76 | -0.53% | 0.81x |
| 5 | MORPHO/USD | 54.848 | 1.36099 | -0.15% | 1.91x |
| 6 | TAO/USD | 52.525 | 150.3513 | -0.06% | 0.81x |
| 7 | ALGO/USD | 48.315 | 0.0947 | -0.21% | 0.02x |
| 8 | TIA/USD | 47.840 | 0.2419 | -0.21% | 2.27x |
| 9 | CC/USD | 46.372 | 0.0718 | -0.26% | 0.39x |
| 10 | UNI/USD | 42.309 | 3.9883 | -0.45% | 0.84x |
| 11 | TRX/USD | 39.709 | 0.278124 | +0.03% | 0.25x |
| 12 | HBAR/USD | 32.899 | 0.04738 | -0.19% | 0.82x |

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

- Persisted scans: 4106; predictions: 39445; observations: 2484168.
- Matured sampled outcomes across 1/6/24/48h: 117046; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49282868808 · **Generation:** 4106 · **Legacy run:** 49282868808
**Main quote time:** 2026-12-14T12:12:33.886094+00:00 · **Legacy report time:** 2026-12-14T12:13:29.241232+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00726 | 89.71 | +1.40% | 1.57x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | TRUMP/USD | 0.8204 | 65.71 | -3.10% | 3.15x | MODERATE 53/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | MORPHO/USD | 1.36099 | 63.21 | -0.15% | 1.91x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 4 | TIA/USD | 0.2419 | 59.54 | -0.21% | 2.27x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 5 | MOG/USD | 5.883e-08 | 54.62 | -3.06% | 1.93x | WEAK 37/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | HYPE/USD | 61.76 | 52.32 | -0.53% | 0.81x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 7 | TAO/USD | 150.3513 | 50.33 | -0.06% | 0.81x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 8 | CC/USD | 0.0718 | 38.94 | -0.26% | 0.39x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | UNI/USD | 3.9883 | 38.46 | -0.45% | 0.84x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 10 | ALGO/USD | 0.0947 | 37.51 | -0.21% | 0.02x | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | TRX/USD | 0.278124 | 32.37 | +0.03% | 0.25x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 12 | HBAR/USD | 0.04738 | 30.18 | -0.19% | 0.82x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00727 | 81.84 | +1.40% | 1.57x | 5177 | STRONG 86/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
