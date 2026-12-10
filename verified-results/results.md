# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T13:19:46.182792+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48554086457
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d0603c9cd951b76602e7d14f2e00b12cdbe326e1 (atomic ledger/results publication)
**Ledger generation:** 3681 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 583; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.734 | 105.796 | 94.762 | +7.56% | +1.48% | 1.36x | 10.5 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CAP/USD | 0.097626 | 76.668 | 63.710 | +4.82% | +1.18% | 1.70x | 26.5 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.07945 | 70.928 | 50.971 | +3.32% | +1.10% | 2.44x | 18.8 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | FET/USD | 0.0918 | 69.900 | 72.626 | +5.64% | -0.11% | 0.78x | 21.8 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | AAVE/USD | 94.75 | 62.215 | 64.520 | +2.26% | +0.12% | 0.71x | 5.3 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BLESS/USD | 0.016703 | 52.977 | 39.929 | +1.67% | +3.96% | 0.33x | 25.3 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | MORPHO/USD | 1.30108 | 52.185 | 36.436 | +1.44% | +0.15% | 3.75x | 11.2 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5403 | 49.489 | 45.400 | +0.33% | -0.35% | 1.58x | 3.7 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TIA/USD | 0.252 | 41.014 | 38.532 | +1.61% | +0.16% | 1.17x | 7.9 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.76861 | 33.788 | 29.734 | +0.53% | +1.12% | 0.85x | 36.4 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | XDC/USD | 0.0244 | 33.433 | 38.589 | +1.96% | +0.54% | 0.22x | 16.4 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | PIEVERSE/USD | 4.3691 | 33.101 | 31.690 | +0.83% | -0.60% | 1.44x | 13.7 | 2026-12-10T13:19:37.196255+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.762 | 26.734 | +1.48% | 1.36x |
| 2 | FET/USD | 72.626 | 0.0918 | -0.11% | 0.78x |
| 3 | AAVE/USD | 64.520 | 94.75 | +0.12% | 0.71x |
| 4 | CAP/USD | 63.710 | 0.097626 | +1.18% | 1.70x |
| 5 | TRUST/USD | 50.971 | 0.07945 | +1.10% | 2.44x |
| 6 | DOT/USD | 45.400 | 0.5403 | -0.35% | 1.58x |
| 7 | BLESS/USD | 39.929 | 0.016703 | +3.96% | 0.33x |
| 8 | XDC/USD | 38.589 | 0.0244 | +0.54% | 0.22x |
| 9 | TIA/USD | 38.532 | 0.252 | +0.16% | 1.17x |
| 10 | MORPHO/USD | 36.436 | 1.30108 | +0.15% | 3.75x |
| 11 | PIEVERSE/USD | 31.690 | 4.3691 | -0.60% | 1.44x |
| 12 | DGAI/USD | 29.734 | 0.76861 | +1.12% | 0.85x |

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

- Persisted scans: 3681; predictions: 34559; observations: 2229561.
- Matured sampled outcomes across 1/6/24/48h: 97492; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48554086457 · **Generation:** 3681 · **Legacy run:** 48554086457
**Main quote time:** 2026-12-10T13:19:46.182792+00:00 · **Legacy report time:** 2026-12-10T13:20:26.713488+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.734 | 105.80 | +1.48% | 1.36x | STRONG 100/100 | HIGH 61/100 | Watch |
| 2 | CAP/USD ⭐ | 0.097626 | 76.67 | +1.18% | 1.70x | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 3 | TRUST/USD ⭐ | 0.07945 | 70.93 | +1.10% | 2.44x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 4 | FET/USD | 0.0918 | 69.90 | -0.11% | 0.78x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | AAVE/USD | 94.75 | 62.21 | +0.12% | 0.71x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 6 | BLESS/USD | 0.016703 | 52.98 | +3.96% | 0.33x | MODERATE 46/100 | EXTREME 92/100 | Do nothing |
| 7 | MORPHO/USD | 1.30108 | 52.19 | +0.15% | 3.75x | MODERATE 66/100 | HIGH 66/100 | Watch |
| 8 | DOT/USD | 0.5403 | 49.49 | -0.35% | 1.58x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 9 | TIA/USD | 0.252 | 41.01 | +0.16% | 1.17x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 10 | DGAI/USD | 0.76861 | 33.79 | +1.12% | 0.85x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | XDC/USD | 0.0244 | 33.43 | +0.54% | 0.22x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 12 | PIEVERSE/USD | 4.3691 | 33.10 | -0.60% | 1.44x | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.681 | 92.38 | +0.66% | 2.35x | 12582 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.097517 | 85.86 | +2.16% | 1.37x | 17564 | STRONG 83/100 | HIGH 67/100 | Watch |
| 3 | TRUST/USD ⭐ | 0.08028 | 85.04 | +0.97% | 2.95x | 5814 | STRONG 98/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** VVV/USD, CAP/USD, TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
