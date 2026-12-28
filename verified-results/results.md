# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T23:32:54.193074+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52408664536
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e6ec20eb11de686a58a06f4e3d526d645ff2d1b2 (atomic ledger/results publication)
**Ledger generation:** 5725 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 817.46 | 79.874 | 70.848 | +2.81% | +0.49% | 1.66x | 7.7 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.0035 | 74.108 | 75.159 | +4.60% | +0.90% | 0.45x | 11.4 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04062 | 68.043 | 64.082 | +3.68% | +0.72% | 1.03x | 9.8 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.06837 | 66.783 | 60.303 | +4.21% | +0.12% | 1.59x | 11.7 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10681 | 64.315 | 69.673 | +4.50% | -0.04% | 0.48x | 5.6 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7608 | 60.681 | 59.338 | +3.95% | -0.29% | 1.28x | 1.3 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 7 | QNT/USD | 117.83 | 60.060 | 42.653 | +1.40% | +0.48% | 7.98x | 9.3 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 8 | AAVE/USD | 94.84 | 55.436 | 38.566 | +0.68% | +0.37% | 5.29x | 8.4 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | RIVER/USD | 1.3997 | 55.114 | 62.832 | +5.16% | -0.20% | 0.33x | 11.4 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | SOL/USD | 60.11 | 52.439 | 58.267 | +0.59% | +0.32% | 0.26x | 1.7 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | JTO/USD | 0.16866 | 51.468 | 55.435 | +4.27% | +0.51% | 0.35x | 10.7 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | DGAI/USD | 0.71794 | 37.278 | 35.932 | +0.71% | +0.15% | 1.06x | 25.1 | 2026-12-28T23:32:48.495602+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 75.159 | 0.0035 | +0.90% | 0.45x |
| 2 | ZEC/USD | 70.848 | 817.46 | +0.49% | 1.66x |
| 3 | ALGO/USD | 69.673 | 0.10681 | -0.04% | 0.48x |
| 4 | NIGHT/USD | 64.082 | 0.04062 | +0.72% | 1.03x |
| 5 | RIVER/USD | 62.832 | 1.3997 | -0.20% | 0.33x |
| 6 | FARTCOIN/USD | 60.303 | 0.06837 | +0.12% | 1.59x |
| 7 | TRUMP/USD | 59.338 | 0.7608 | -0.29% | 1.28x |
| 8 | SOL/USD | 58.267 | 60.11 | +0.32% | 0.26x |
| 9 | JTO/USD | 55.435 | 0.16866 | +0.51% | 0.35x |
| 10 | QNT/USD | 42.653 | 117.83 | +0.48% | 7.98x |
| 11 | AAVE/USD | 38.566 | 94.84 | +0.37% | 5.29x |
| 12 | DGAI/USD | 35.932 | 0.71794 | +0.15% | 1.06x |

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

- Persisted scans: 5725; predictions: 54872; observations: 3457250.
- Matured sampled outcomes across 1/6/24/48h: 167459; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52408664536 · **Generation:** 5725 · **Legacy run:** 52408664536
**Main quote time:** 2026-12-28T23:32:54.193074+00:00 · **Legacy report time:** 2026-12-28T23:33:31.484154+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 817.46 | 79.87 | +0.49% | 1.66x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.0035 | 74.11 | +0.90% | 0.45x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04062 | 68.04 | +0.72% | 1.03x | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | FARTCOIN/USD ⭐ | 0.06837 | 66.78 | +0.12% | 1.59x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD | 0.10681 | 64.31 | -0.04% | 0.48x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 6 | TRUMP/USD | 0.7608 | 60.68 | -0.29% | 1.28x | WEAK 40/100 | HIGH 66/100 | Watch |
| 7 | QNT/USD | 117.83 | 60.06 | +0.48% | 7.98x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | AAVE/USD | 94.84 | 55.44 | +0.37% | 5.29x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | RIVER/USD | 1.3997 | 55.11 | -0.20% | 0.33x | WEAK 28/100 | EXTREME 87/100 | Do nothing |
| 10 | SOL/USD | 60.11 | 52.44 | +0.32% | 0.26x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | JTO/USD | 0.16866 | 51.47 | +0.51% | 0.35x | MODERATE 51/100 | EXTREME 88/100 | Do nothing |
| 12 | DGAI/USD | 0.71794 | 37.28 | +0.15% | 1.06x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0406 | 75.74 | +0.72% | 1.03x | 28273 | STRONG 78/100 | HIGH 68/100 | Watch |
| 2 | ZEC/USD ⭐ | 817.17 | 75.23 | +0.49% | 1.66x | 24426 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD ⭐ | 0.06825 | 74.47 | +0.12% | 1.59x | 2368 | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | UNI/USD | 4.5644 | 53.63 | +0.56% | 6.94x | 5083 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, NIGHT/USD, FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
