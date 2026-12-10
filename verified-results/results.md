# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T20:55:07.588186+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48644360150
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 67b866206f1f0ad0b445b77552469516917cd92e (atomic ledger/results publication)
**Ledger generation:** 3719 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.100183 | 91.539 | 82.712 | +7.57% | +0.50% | 1.63x | 6.1 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | APE/USD | 0.05205 | 87.123 | 73.082 | +7.01% | -0.19% | 3.56x | 9.6 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3005 | 81.656 | 70.148 | +6.11% | -0.69% | 2.50x | 16.7 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09799 | 74.496 | 75.890 | +4.17% | +0.74% | 0.49x | 7.1 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LTC/USD | 36.18 | 69.536 | 57.694 | +0.78% | -0.63% | 3.83x | 5.5 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | FET/USD | 0.0889 | 50.415 | 46.934 | +2.30% | -0.56% | 1.63x | 22.5 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | STRK/USD | 0.04349 | 43.054 | 44.392 | +0.95% | +0.69% | 0.52x | 9.2 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | JTO/USD | 0.15747 | 39.243 | 42.888 | +2.52% | -0.81% | 1.04x | 11.4 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | WEAK 25/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4614 | 30.241 | 36.700 | +1.58% | +0.06% | 0.32x | 13.7 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.29236 | 23.274 | 34.802 | +0.76% | -0.64% | 0.17x | 3.7 | 2026-12-10T20:55:01.526486+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 82.712 | 0.100183 | +0.50% | 1.63x |
| 2 | ALGO/USD | 75.890 | 0.09799 | +0.74% | 0.49x |
| 3 | APE/USD | 73.082 | 0.05205 | -0.19% | 3.56x |
| 4 | GRASS/USD | 70.148 | 0.3005 | -0.69% | 2.50x |
| 5 | LTC/USD | 57.694 | 36.18 | -0.63% | 3.83x |
| 6 | FET/USD | 46.934 | 0.0889 | -0.56% | 1.63x |
| 7 | STRK/USD | 44.392 | 0.04349 | +0.69% | 0.52x |
| 8 | JTO/USD | 42.888 | 0.15747 | -0.81% | 1.04x |
| 9 | PEARL/USD | 36.700 | 1.4614 | +0.06% | 0.32x |
| 10 | MORPHO/USD | 34.802 | 1.29236 | -0.64% | 0.17x |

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

- Persisted scans: 3719; predictions: 34988; observations: 2251919.
- Matured sampled outcomes across 1/6/24/48h: 98946; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48644360150 · **Generation:** 3719 · **Legacy run:** 48644360150
**Main quote time:** 2026-12-10T20:55:07.588186+00:00 · **Legacy report time:** 2026-12-10T20:55:45.831758+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.100183 | 91.54 | +0.50% | 1.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | APE/USD | 0.05205 | 87.12 | -0.19% | 3.56x | STRONG 74/100 | HIGH 66/100 | Watch |
| 3 | GRASS/USD | 0.3005 | 81.66 | -0.69% | 2.50x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 4 | ALGO/USD | 0.09799 | 74.50 | +0.74% | 0.49x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 5 | LTC/USD | 36.18 | 69.54 | -0.63% | 3.83x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | FET/USD | 0.0889 | 50.42 | -0.56% | 1.63x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 7 | STRK/USD | 0.04349 | 43.05 | +0.69% | 0.52x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | JTO/USD | 0.15747 | 39.24 | -0.81% | 1.04x | WEAK 25/100 | EXTREME 86/100 | Do nothing |
| 9 | PEARL/USD | 1.4614 | 30.24 | +0.06% | 0.32x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | MORPHO/USD | 1.29236 | 23.27 | -0.64% | 0.17x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.100183 | 83.29 | +0.50% | 1.63x | 11789 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
