# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T01:20:53.237738+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48911467715
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 057988f38c52feb7a1f420adb4bd2da62af622c9 (atomic ledger/results publication)
**Ledger generation:** 3851 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.123 | 72.808 | 47.541 | +2.93% | +2.76% | 2.15x | 8.1 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47235.3 | 51.973 | 59.503 | +0.64% | -0.12% | 0.31x | 0.0 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | SYRUP/USD | 0.06793 | 51.466 | 30.869 | +1.21% | +1.12% | 4.85x | 17.7 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | XMR/USD | 339.7 | 48.853 | 52.416 | +0.47% | +0.60% | 0.34x | 11.8 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | VVV/USD | 22.101 | 46.358 | 56.811 | +1.07% | -0.19% | 0.05x | 7.7 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XDG/USD | 0.0473996 | 43.671 | 49.946 | +0.25% | -0.12% | 0.43x | 0.1 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.654 | 42.143 | 48.462 | +1.65% | -0.71% | 0.73x | 0.6 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | BNB/USD | 446.93 | 31.796 | 37.685 | +0.32% | -0.11% | 0.47x | 1.8 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | AVAX/USD | 5.72 | 30.805 | 39.192 | +0.70% | +0.10% | 0.11x | 3.5 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | RIVER/USD | 0.9488 | 30.774 | 26.799 | +0.74% | +0.73% | 1.03x | 23.3 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 1.894 | 16.563 | 24.815 | +0.85% | -0.37% | 0.36x | 26.5 | 2026-12-12T01:20:45.472032+00:00 | Not calibrated | WEAK 3/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 59.503 | 47235.3 | -0.12% | 0.31x |
| 2 | VVV/USD | 56.811 | 22.101 | -0.19% | 0.05x |
| 3 | XMR/USD | 52.416 | 339.7 | +0.60% | 0.34x |
| 4 | XDG/USD | 49.946 | 0.0473996 | -0.12% | 0.43x |
| 5 | PEARL/USD | 48.462 | 1.654 | -0.71% | 0.73x |
| 6 | PONS/USD | 47.541 | 0.123 | +2.76% | 2.15x |
| 7 | AVAX/USD | 39.192 | 5.72 | +0.10% | 0.11x |
| 8 | BNB/USD | 37.685 | 446.93 | -0.11% | 0.47x |
| 9 | SYRUP/USD | 30.869 | 0.06793 | +1.12% | 4.85x |
| 10 | RIVER/USD | 26.799 | 0.9488 | +0.73% | 1.03x |
| 11 | LIGHTER/USD | 24.815 | 1.894 | -0.37% | 0.36x |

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

- Persisted scans: 3851; predictions: 36452; observations: 2330736.
- Matured sampled outcomes across 1/6/24/48h: 105016; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 764 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48911467715 · **Generation:** 3851 · **Legacy run:** 48911467715
**Main quote time:** 2026-12-12T01:20:53.237738+00:00 · **Legacy report time:** 2026-12-12T01:21:42.604731+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.123 | 72.81 | +2.76% | 2.15x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XBT/USD | 47235.3 | 51.97 | -0.12% | 0.31x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | SYRUP/USD ⭐ | 0.06793 | 51.47 | +1.12% | 4.85x | STRONG 86/100 | VERY_HIGH 73/100 | Watch |
| 4 | XMR/USD | 339.7 | 48.85 | +0.60% | 0.34x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | VVV/USD | 22.101 | 46.36 | -0.19% | 0.05x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XDG/USD | 0.0473996 | 43.67 | -0.12% | 0.43x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PEARL/USD | 1.654 | 42.14 | -0.71% | 0.73x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | BNB/USD | 446.93 | 31.80 | -0.11% | 0.47x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | AVAX/USD | 5.72 | 30.80 | +0.10% | 0.11x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 10 | RIVER/USD | 0.9488 | 30.77 | +0.73% | 1.03x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 11 | LIGHTER/USD | 1.894 | 16.56 | -0.37% | 0.36x | WEAK 3/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1234 | 74.41 | +2.76% | 2.15x | 3631 | STRONG 97/100 | VERY_HIGH 73/100 | Watch |
| 2 | SYRUP/USD ⭐ | 0.06811 | 48.13 | +1.12% | 4.85x | 2197 | STRONG 74/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** PONS/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
