# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T19:32:46.822521+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46726907393
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 82ec6256e9b7d9658c1d9a16a61408c67c016f07 (atomic ledger/results publication)
**Ledger generation:** 2628 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002972 | 96.742 | 91.665 | +6.03% | -0.44% | 1.73x | 10.1 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | WLFI/USD | 0.0146 | 85.264 | 75.088 | +11.62% | +0.76% | 1.64x | 13.7 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | SYRUP/USD | 0.07831 | 81.038 | 67.056 | +11.81% | -0.20% | 2.94x | 20.4 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | ETH/USD | 1688.62 | 77.820 | 65.549 | +1.51% | -0.05% | 2.25x | 0.1 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.109 | 76.816 | 82.444 | +5.01% | -0.46% | 0.67x | 9.2 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NEAR/USD | 3.2813 | 71.404 | 83.730 | +4.58% | -0.76% | 0.15x | 6.7 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 871.42 | 67.371 | 75.942 | +3.37% | -0.20% | 0.25x | 5.3 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PYTH/USD | 0.04941 | 65.143 | 69.796 | +6.40% | -0.38% | 0.73x | 12.2 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | WEAK 33/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | VVV/USD | 25.211 | 62.910 | 72.675 | +3.43% | -0.36% | 0.20x | 8.7 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XBT/USD | 60661.5 | 61.530 | 68.201 | +1.89% | -0.09% | 0.38x | 0.0 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6809 | 59.734 | 66.504 | +1.75% | -0.41% | 0.53x | 1.5 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | BNB/USD | 562.82 | 59.727 | 47.239 | +1.65% | -0.11% | 2.30x | 1.4 | 2026-12-01T19:32:37.725865+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 91.665 | 0.002972 | -0.44% | 1.73x |
| 2 | NEAR/USD | 83.730 | 3.2813 | -0.76% | 0.15x |
| 3 | ENA/USD | 82.444 | 0.109 | -0.46% | 0.67x |
| 4 | ZEC/USD | 75.942 | 871.42 | -0.20% | 0.25x |
| 5 | WLFI/USD | 75.088 | 0.0146 | +0.76% | 1.64x |
| 6 | VVV/USD | 72.675 | 25.211 | -0.36% | 0.20x |
| 7 | PYTH/USD | 69.796 | 0.04941 | -0.38% | 0.73x |
| 8 | XBT/USD | 68.201 | 60661.5 | -0.09% | 0.38x |
| 9 | SYRUP/USD | 67.056 | 0.07831 | -0.20% | 2.94x |
| 10 | SUI/USD | 66.504 | 0.6809 | -0.41% | 0.53x |
| 11 | ETH/USD | 65.549 | 1688.62 | -0.05% | 2.25x |
| 12 | BNB/USD | 47.239 | 562.82 | -0.11% | 2.30x |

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

- Persisted scans: 2628; predictions: 23732; observations: 1593044.
- Matured sampled outcomes across 1/6/24/48h: 63451; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 228 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46726907393 · **Generation:** 2628 · **Legacy run:** 46726907393
**Main quote time:** 2026-12-01T19:32:46.822521+00:00 · **Legacy report time:** 2026-12-01T19:33:49.821286+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002972 | 96.74 | -0.44% | 1.73x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 2 | WLFI/USD ⭐ | 0.0146 | 85.26 | +0.76% | 1.64x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | SYRUP/USD | 0.07831 | 81.04 | -0.20% | 2.94x | MODERATE 61/100 | VERY_HIGH 78/100 | Watch |
| 4 | ETH/USD | 1688.62 | 77.82 | -0.05% | 2.25x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD | 0.109 | 76.82 | -0.46% | 0.67x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 6 | NEAR/USD | 3.2813 | 71.40 | -0.76% | 0.15x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 871.42 | 67.37 | -0.20% | 0.25x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 8 | PYTH/USD | 0.04941 | 65.14 | -0.38% | 0.73x | WEAK 33/100 | EXTREME 94/100 | Do nothing |
| 9 | VVV/USD | 25.211 | 62.91 | -0.36% | 0.20x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | XBT/USD | 60661.5 | 61.53 | -0.09% | 0.38x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.6809 | 59.73 | -0.41% | 0.53x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | BNB/USD | 562.82 | 59.73 | -0.11% | 2.30x | MODERATE 60/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00092419 | 82.16 | +1.16% | 3.55x | 7135 | STRONG 81/100 | VERY_HIGH 82/100 | Watch |
| 2 | WLFI/USD ⭐ | 0.0146 | 79.05 | +0.76% | 1.64x | 7297 | STRONG 90/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** WLFI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
