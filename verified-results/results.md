# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T22:52:06.292647+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47220533646
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d9e0dff2af67fa8a635cd2d762df1f39c6ac9e65 (atomic ledger/results publication)
**Ledger generation:** 2919 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 6.361 | 99.327 | 91.016 | +5.59% | +0.41% | 1.63x | 6.3 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.8317 | 93.752 | 85.652 | +7.23% | -0.16% | 1.89x | 2.4 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.05164 | 93.002 | 98.132 | +8.31% | +0.10% | 0.44x | 1.9 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5545 | 86.450 | 89.028 | +6.22% | +0.15% | 0.67x | 7.7 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | MORPHO/USD | 1.6316 | 68.609 | 69.178 | +5.68% | +0.01% | 0.94x | 14.9 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HYPE/USD | 65.73 | 63.406 | 70.272 | +2.40% | -0.83% | 0.73x | 3.0 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PAXG/USD | 3717.23 | 63.335 | 71.194 | +2.42% | -0.05% | 0.24x | 1.5 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.05075 | 61.627 | 58.158 | +1.54% | -0.37% | 1.53x | 5.9 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ARB/USD | 0.1216 | 60.929 | 62.081 | +4.38% | -0.08% | 0.93x | 16.5 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | XAUT/USD | 3714.5 | 54.351 | 64.223 | +2.27% | -0.03% | 0.03x | 0.3 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.04625 | 43.415 | 43.188 | +1.76% | -0.64% | 1.34x | 6.5 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 12 | W/USD | 0.008974 | 32.080 | 38.986 | +1.13% | -0.25% | 0.44x | 5.6 | 2026-12-03T22:51:57.463879+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 98.132 | 0.05164 | +0.10% | 0.44x |
| 2 | INJ/USD | 91.016 | 6.361 | +0.41% | 1.63x |
| 3 | PEARL/USD | 89.028 | 1.5545 | +0.15% | 0.67x |
| 4 | TRUMP/USD | 85.652 | 0.8317 | -0.16% | 1.89x |
| 5 | PAXG/USD | 71.194 | 3717.23 | -0.05% | 0.24x |
| 6 | HYPE/USD | 70.272 | 65.73 | -0.83% | 0.73x |
| 7 | MORPHO/USD | 69.178 | 1.6316 | +0.01% | 0.94x |
| 8 | XAUT/USD | 64.223 | 3714.5 | -0.03% | 0.03x |
| 9 | ARB/USD | 62.081 | 0.1216 | -0.08% | 0.93x |
| 10 | HBAR/USD | 58.158 | 0.05075 | -0.37% | 1.53x |
| 11 | XPL/USD | 43.188 | 0.04625 | -0.64% | 1.34x |
| 12 | W/USD | 38.986 | 0.008974 | -0.25% | 0.44x |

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

- Persisted scans: 2919; predictions: 26709; observations: 1770632.
- Matured sampled outcomes across 1/6/24/48h: 73615; gap abstentions: 28587. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47220533646 · **Generation:** 2919 · **Legacy run:** 47220533646
**Main quote time:** 2026-12-03T22:52:06.292647+00:00 · **Legacy report time:** 2026-12-03T22:52:51.436288+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 6.361 | 99.33 | +0.41% | 1.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD | 0.8317 | 93.75 | -0.16% | 1.89x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.05164 | 93.00 | +0.10% | 0.44x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEARL/USD | 1.5545 | 86.45 | +0.15% | 0.67x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | MORPHO/USD | 1.6316 | 68.61 | +0.01% | 0.94x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 6 | HYPE/USD | 65.73 | 63.41 | -0.83% | 0.73x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | PAXG/USD | 3717.23 | 63.34 | -0.05% | 0.24x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | HBAR/USD | 0.05075 | 61.63 | -0.37% | 1.53x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | ARB/USD | 0.1216 | 60.93 | -0.08% | 0.93x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | XAUT/USD | 3714.5 | 54.35 | -0.03% | 0.03x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XPL/USD | 0.04625 | 43.42 | -0.64% | 1.34x | WEAK 42/100 | HIGH 66/100 | Watch |
| 12 | W/USD | 0.008974 | 32.08 | -0.25% | 0.44x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 6.351 | 94.28 | +0.41% | 1.63x | 15975 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | JUP/USD | 0.23939 | 74.76 | +0.46% | 1.04x | 4878 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
