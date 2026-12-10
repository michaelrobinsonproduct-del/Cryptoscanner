# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T04:34:59.303507+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48472340958
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7bc54918b7fa828389f5c984c7c5b785366343f7 (atomic ledger/results publication)
**Ledger generation:** 3631 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08137 | 84.122 | 73.623 | +5.81% | +1.70% | 1.20x | 19.8 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TAO/USD | 151.5981 | 71.731 | 58.562 | +0.98% | +0.41% | 2.11x | 6.6 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | FET/USD | 0.0884 | 62.355 | 47.355 | +1.73% | +0.00% | 3.50x | 22.6 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 4 | XMR/USD | 361.42 | 55.740 | 59.592 | +1.17% | +0.19% | 0.52x | 7.2 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ZEC/USD | 804.53 | 54.003 | 60.293 | +1.24% | -0.22% | 0.48x | 6.7 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | VVV/USD | 25.477 | 53.969 | 63.529 | +2.50% | -0.36% | 0.23x | 9.8 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ZAMA/USD | 0.04171 | 48.703 | 44.221 | +2.61% | +0.27% | 1.32x | 9.6 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 8 | FARTCOIN/USD | 0.05823 | 46.188 | 29.986 | +0.33% | +0.24% | 4.04x | 12.0 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 9 | DOT/USD | 0.545 | 45.350 | 50.588 | +1.21% | +0.24% | 0.36x | 5.5 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | MON/USD | 0.00747 | 43.732 | 33.733 | +0.54% | +0.67% | 1.66x | 13.4 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TIA/USD | 0.2496 | 42.723 | 31.937 | +0.65% | +0.77% | 1.70x | 8.0 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 12 | SHIB/USD | 3.314e-06 | 38.722 | 29.207 | +0.27% | +0.36% | 1.77x | 9.1 | 2026-12-10T04:34:51.565537+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 73.623 | 0.08137 | +1.70% | 1.20x |
| 2 | VVV/USD | 63.529 | 25.477 | -0.36% | 0.23x |
| 3 | ZEC/USD | 60.293 | 804.53 | -0.22% | 0.48x |
| 4 | XMR/USD | 59.592 | 361.42 | +0.19% | 0.52x |
| 5 | TAO/USD | 58.562 | 151.5981 | +0.41% | 2.11x |
| 6 | DOT/USD | 50.588 | 0.545 | +0.24% | 0.36x |
| 7 | FET/USD | 47.355 | 0.0884 | +0.00% | 3.50x |
| 8 | ZAMA/USD | 44.221 | 0.04171 | +0.27% | 1.32x |
| 9 | MON/USD | 33.733 | 0.00747 | +0.67% | 1.66x |
| 10 | TIA/USD | 31.937 | 0.2496 | +0.77% | 1.70x |
| 11 | FARTCOIN/USD | 29.986 | 0.05823 | +0.24% | 4.04x |
| 12 | SHIB/USD | 29.207 | 3.314e-06 | +0.36% | 1.77x |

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

- Persisted scans: 3631; predictions: 34139; observations: 2199904.
- Matured sampled outcomes across 1/6/24/48h: 96144; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 641 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48472340958 · **Generation:** 3631 · **Legacy run:** 48472340958
**Main quote time:** 2026-12-10T04:34:59.303507+00:00 · **Legacy report time:** 2026-12-10T04:35:38.196686+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.08137 | 84.12 | +1.70% | 1.20x | STRONG 72/100 | HIGH 68/100 | Watch |
| 2 | TAO/USD | 151.5981 | 71.73 | +0.41% | 2.11x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | FET/USD ⭐ | 0.0884 | 62.35 | +0.00% | 3.50x | STRONG 76/100 | HIGH 67/100 | Watch |
| 4 | XMR/USD | 361.42 | 55.74 | +0.19% | 0.52x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 5 | ZEC/USD | 804.53 | 54.00 | -0.22% | 0.48x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | VVV/USD | 25.477 | 53.97 | -0.36% | 0.23x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ZAMA/USD | 0.04171 | 48.70 | +0.27% | 1.32x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 8 | FARTCOIN/USD | 0.05823 | 46.19 | +0.24% | 4.04x | STRONG 73/100 | HIGH 66/100 | Watch |
| 9 | DOT/USD | 0.545 | 45.35 | +0.24% | 0.36x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | MON/USD | 0.00747 | 43.73 | +0.67% | 1.66x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 11 | TIA/USD | 0.2496 | 42.72 | +0.77% | 1.70x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 12 | SHIB/USD | 3.314e-06 | 38.72 | +0.36% | 1.77x | MODERATE 64/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0887 | 65.17 | +0.11% | 3.86x | 8251 | STRONG 78/100 | HIGH 67/100 | Watch |

**Same-run overlap:** FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
