# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T16:46:20.993429+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48595481255
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ad86adb5bfea769f653a3d2d3f2af97234e0e03d (atomic ledger/results publication)
**Ledger generation:** 3697 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 588; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.100689 | 85.105 | 90.369 | +8.11% | +0.16% | 0.39x | 0.1 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | VVV/USD | 25.234 | 71.166 | 60.757 | +1.52% | -0.92% | 3.82x | 8.3 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04452 | 65.320 | 52.855 | +3.34% | +2.05% | 1.22x | 27.1 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | FET/USD | 0.0894 | 59.117 | 57.758 | +2.88% | +0.34% | 0.97x | 11.2 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 5 | AAVE/USD | 92.98 | 54.250 | 45.890 | +0.35% | +0.04% | 1.81x | 6.5 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDC/USD | 0.02425 | 48.760 | 32.105 | +1.34% | +0.33% | 5.55x | 20.6 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | JTO/USD | 0.16917 | 46.506 | 60.645 | +10.14% | -2.71% | 0.94x | 30.3 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | WEAK 18/100 | EXTREME 96/100 | Do nothing | WATCH |
| 8 | GRASS/USD | 0.2886 | 38.581 | 38.322 | +1.91% | +0.73% | 0.66x | 17.3 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | MORPHO/USD | 1.29635 | 35.721 | 34.943 | +1.07% | -0.19% | 1.17x | 8.0 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.4578 | 32.738 | 27.879 | +1.33% | -0.18% | 1.58x | 28.2 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 11 | PIEVERSE/USD | 4.3952 | 26.354 | 35.037 | +1.43% | -0.32% | 0.29x | 15.3 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | TRUST/USD | 0.0772 | 24.379 | 30.509 | +0.39% | -0.21% | 0.49x | 16.8 | 2026-12-10T16:46:13.103057+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 90.369 | 0.100689 | +0.16% | 0.39x |
| 2 | VVV/USD | 60.757 | 25.234 | -0.92% | 3.82x |
| 3 | JTO/USD | 60.645 | 0.16917 | -2.71% | 0.94x |
| 4 | FET/USD | 57.758 | 0.0894 | +0.34% | 0.97x |
| 5 | STRK/USD | 52.855 | 0.04452 | +2.05% | 1.22x |
| 6 | AAVE/USD | 45.890 | 92.98 | +0.04% | 1.81x |
| 7 | GRASS/USD | 38.322 | 0.2886 | +0.73% | 0.66x |
| 8 | PIEVERSE/USD | 35.037 | 4.3952 | -0.32% | 0.29x |
| 9 | MORPHO/USD | 34.943 | 1.29635 | -0.19% | 1.17x |
| 10 | XDC/USD | 32.105 | 0.02425 | +0.33% | 5.55x |
| 11 | TRUST/USD | 30.509 | 0.0772 | -0.21% | 0.49x |
| 12 | PEARL/USD | 27.879 | 1.4578 | -0.18% | 1.58x |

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

- Persisted scans: 3697; predictions: 34749; observations: 2238926.
- Matured sampled outcomes across 1/6/24/48h: 98056; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48595481255 · **Generation:** 3697 · **Legacy run:** 48595481255
**Main quote time:** 2026-12-10T16:46:20.993429+00:00 · **Legacy report time:** 2026-12-10T16:47:03.884369+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.100689 | 85.11 | +0.16% | 0.39x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 2 | VVV/USD | 25.234 | 71.17 | -0.92% | 3.82x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD ⭐ | 0.04452 | 65.32 | +2.05% | 1.22x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 4 | FET/USD | 0.0894 | 59.12 | +0.34% | 0.97x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 5 | AAVE/USD | 92.98 | 54.25 | +0.04% | 1.81x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 6 | XDC/USD ⭐ | 0.02425 | 48.76 | +0.33% | 5.55x | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 7 | JTO/USD | 0.16917 | 46.51 | -2.71% | 0.94x | WEAK 18/100 | EXTREME 96/100 | Do nothing |
| 8 | GRASS/USD | 0.2886 | 38.58 | +0.73% | 0.66x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 9 | MORPHO/USD | 1.29635 | 35.72 | -0.19% | 1.17x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | PEARL/USD | 1.4578 | 32.74 | -0.18% | 1.58x | WEAK 26/100 | VERY_HIGH 78/100 | Do nothing |
| 11 | PIEVERSE/USD | 4.3952 | 26.35 | -0.32% | 0.29x | WEAK 13/100 | EXTREME 87/100 | Do nothing |
| 12 | TRUST/USD | 0.0772 | 24.38 | -0.21% | 0.49x | WEAK 12/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04452 | 76.94 | +2.05% | 1.22x | 6774 | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 2 | XDC/USD ⭐ | 0.02429 | 50.86 | +0.33% | 5.55x | 4091 | STRONG 85/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** STRK/USD, XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
