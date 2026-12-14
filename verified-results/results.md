# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T07:21:25.322646+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49233540085
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 70878bb30aa1b77198399efa130d7e815683d341 (atomic ledger/results publication)
**Ledger generation:** 4082 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1483.56 | 77.312 | 61.837 | +0.98% | +0.10% | 6.62x | 0.1 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | MON/USD | 0.00752 | 66.331 | 75.215 | +11.24% | -0.79% | 0.51x | 13.3 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | LINK/USD | 7.3136 | 61.770 | 46.266 | +1.47% | +0.10% | 14.60x | 2.5 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | UNI/USD | 4.026 | 61.437 | 47.940 | +1.77% | -0.26% | 2.48x | 6.0 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 57.97 | 60.999 | 60.719 | +0.94% | +0.22% | 0.92x | 1.7 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XDG/USD | 0.048027 | 54.749 | 39.325 | +0.34% | +0.08% | 4.76x | 0.0 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 149.0693 | 53.767 | 40.199 | +0.54% | -0.29% | 2.99x | 3.1 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRX/USD | 0.277392 | 52.581 | 37.402 | +0.43% | +0.04% | 2.78x | 0.0 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.09522 | 51.907 | 55.117 | +2.44% | +0.89% | 0.24x | 8.4 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDC/USD | 0.02491 | 45.791 | 52.019 | +4.10% | +0.16% | 0.30x | 16.1 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | HBAR/USD | 0.04814 | 38.468 | 45.322 | +1.97% | +0.00% | 0.31x | 2.1 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03821 | 34.399 | 42.091 | +0.45% | -0.62% | 0.54x | 2.6 | 2026-12-14T07:21:17.507676+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 75.215 | 0.00752 | -0.79% | 0.51x |
| 2 | ETH/USD | 61.837 | 1483.56 | +0.10% | 6.62x |
| 3 | SOL/USD | 60.719 | 57.97 | +0.22% | 0.92x |
| 4 | ALGO/USD | 55.117 | 0.09522 | +0.89% | 0.24x |
| 5 | XDC/USD | 52.019 | 0.02491 | +0.16% | 0.30x |
| 6 | UNI/USD | 47.940 | 4.026 | -0.26% | 2.48x |
| 7 | LINK/USD | 46.266 | 7.3136 | +0.10% | 14.60x |
| 8 | HBAR/USD | 45.322 | 0.04814 | +0.00% | 0.31x |
| 9 | NIGHT/USD | 42.091 | 0.03821 | -0.62% | 0.54x |
| 10 | TAO/USD | 40.199 | 149.0693 | -0.29% | 2.99x |
| 11 | XDG/USD | 39.325 | 0.048027 | +0.08% | 4.76x |
| 12 | TRX/USD | 37.402 | 0.277392 | +0.04% | 2.78x |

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

- Persisted scans: 4082; predictions: 39182; observations: 2469720.
- Matured sampled outcomes across 1/6/24/48h: 116083; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49233540085 · **Generation:** 4082 · **Legacy run:** 49233540085
**Main quote time:** 2026-12-14T07:21:25.322646+00:00 · **Legacy report time:** 2026-12-14T07:22:20.150954+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1483.56 | 77.31 | +0.10% | 6.62x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | MON/USD | 0.00752 | 66.33 | -0.79% | 0.51x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | LINK/USD ⭐ | 7.3136 | 61.77 | +0.10% | 14.60x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD | 4.026 | 61.44 | -0.26% | 2.48x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 57.97 | 61.00 | +0.22% | 0.92x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 6 | XDG/USD | 0.048027 | 54.75 | +0.08% | 4.76x | STRONG 72/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD | 149.0693 | 53.77 | -0.29% | 2.99x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | TRX/USD | 0.277392 | 52.58 | +0.04% | 2.78x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | ALGO/USD | 0.09522 | 51.91 | +0.89% | 0.24x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDC/USD | 0.02491 | 45.79 | +0.16% | 0.30x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 11 | HBAR/USD | 0.04814 | 38.47 | +0.00% | 0.31x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 12 | NIGHT/USD | 0.03821 | 34.40 | -0.62% | 0.54x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1483.34 | 71.75 | +0.10% | 6.62x | 28557 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.31119 | 61.38 | +0.10% | 14.60x | 2526 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
