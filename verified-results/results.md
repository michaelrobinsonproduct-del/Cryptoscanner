# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T19:23:04.470921+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46725008698
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 253ff1b1682ecaa29723a48bc036a01605a42004 (atomic ledger/results publication)
**Ledger generation:** 2627 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002984 | 90.008 | 94.966 | +6.46% | -0.53% | 0.77x | 10.1 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | QNT/USD | 146.54 | 81.506 | 68.517 | +4.71% | -0.40% | 11.81x | 6.8 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6825 | 80.988 | 67.446 | +1.99% | -0.29% | 2.85x | 2.9 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.01462 | 78.468 | 68.106 | +11.77% | +3.00% | 0.54x | 27.4 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | ENA/USD | 0.1093 | 77.577 | 84.296 | +5.30% | -0.73% | 0.69x | 9.2 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 60760.6 | 76.126 | 69.366 | +2.05% | +0.11% | 1.62x | 0.0 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 3.2914 | 74.358 | 86.904 | +4.91% | -1.12% | 0.30x | 4.9 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | ZEC/USD | 873.13 | 68.939 | 77.423 | +3.57% | -0.18% | 0.24x | 5.2 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | VVV/USD | 25.153 | 67.730 | 73.727 | +3.19% | -0.30% | 0.55x | 3.2 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XLM/USD | 0.126211 | 62.788 | 64.297 | +1.69% | -0.15% | 0.92x | 0.1 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | TAO/USD | 186.7255 | 62.147 | 67.410 | +2.18% | -0.08% | 0.51x | 5.7 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.95793 | 61.837 | 66.868 | +1.70% | -0.16% | 0.57x | 0.1 | 2026-12-01T19:22:57.929703+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 94.966 | 0.002984 | -0.53% | 0.77x |
| 2 | NEAR/USD | 86.904 | 3.2914 | -1.12% | 0.30x |
| 3 | ENA/USD | 84.296 | 0.1093 | -0.73% | 0.69x |
| 4 | ZEC/USD | 77.423 | 873.13 | -0.18% | 0.24x |
| 5 | VVV/USD | 73.727 | 25.153 | -0.30% | 0.55x |
| 6 | XBT/USD | 69.366 | 60760.6 | +0.11% | 1.62x |
| 7 | QNT/USD | 68.517 | 146.54 | -0.40% | 11.81x |
| 8 | WLFI/USD | 68.106 | 0.01462 | +3.00% | 0.54x |
| 9 | SUI/USD | 67.446 | 0.6825 | -0.29% | 2.85x |
| 10 | TAO/USD | 67.410 | 186.7255 | -0.08% | 0.51x |
| 11 | XRP/USD | 66.868 | 0.95793 | -0.16% | 0.57x |
| 12 | XLM/USD | 64.297 | 0.126211 | -0.15% | 0.92x |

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

- Persisted scans: 2627; predictions: 23720; observations: 1592433.
- Matured sampled outcomes across 1/6/24/48h: 63404; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 226 (sampled only; not a success-rate estimate).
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

**Writer:** 46725008698 · **Generation:** 2627 · **Legacy run:** 46725008698
**Main quote time:** 2026-12-01T19:23:04.470921+00:00 · **Legacy report time:** 2026-12-01T19:24:03.842826+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002984 | 90.01 | -0.53% | 0.77x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 2 | QNT/USD | 146.54 | 81.51 | -0.40% | 11.81x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | SUI/USD | 0.6825 | 80.99 | -0.29% | 2.85x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | WLFI/USD | 0.01462 | 78.47 | +3.00% | 0.54x | MODERATE 59/100 | EXTREME 92/100 | Do nothing |
| 5 | ENA/USD | 0.1093 | 77.58 | -0.73% | 0.69x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD ⭐ | 60760.6 | 76.13 | +0.11% | 1.62x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 3.2914 | 74.36 | -1.12% | 0.30x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 8 | ZEC/USD | 873.13 | 68.94 | -0.18% | 0.24x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | VVV/USD | 25.153 | 67.73 | -0.30% | 0.55x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 10 | XLM/USD | 0.126211 | 62.79 | -0.15% | 0.92x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | TAO/USD | 186.7255 | 62.15 | -0.08% | 0.51x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.95793 | 61.84 | -0.16% | 0.57x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 60742.6 | 79.06 | +0.11% | 1.62x | 174222 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
