# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T20:12:06.565344+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52375896097
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 77bc325e5a61aadc4fceb8dfa2a52ea62c008729 (atomic ledger/results publication)
**Ledger generation:** 5705 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 810.65 | 91.336 | 66.547 | +1.96% | +1.96% | 4.95x | 4.3 | 2026-12-28T20:12:02.119907+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10505 | 82.073 | 60.782 | +2.78% | +1.26% | 8.97x | 3.8 | 2026-12-28T20:12:02.119907+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | RIVER/USD | 1.3823 | 59.277 | 54.745 | +3.85% | +0.12% | 1.40x | 9.4 | 2026-12-28T20:12:02.119907+00:00 | Not calibrated | MODERATE 65/100 | HIGH 60/100 | Watch | WATCH |
| 4 | MON/USD | 0.0091 | 58.478 | 57.925 | +3.64% | +0.00% | 1.06x | 11.0 | 2026-12-28T20:12:02.119907+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ICNT/USD | 0.2507 | 57.728 | 63.546 | +10.93% | -4.06% | 2.45x | 31.7 | 2026-12-28T20:12:02.119907+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.03953 | 55.462 | 48.753 | +0.89% | +0.64% | 1.35x | 2.5 | 2026-12-28T20:12:02.119907+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71703 | 40.497 | 41.763 | +0.58% | +0.06% | 0.84x | 11.2 | 2026-12-28T20:12:02.119907+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.364 | 34.222 | 43.242 | +1.48% | -0.34% | 0.27x | 5.9 | 2026-12-28T20:12:02.119907+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 66.547 | 810.65 | +1.96% | 4.95x |
| 2 | ICNT/USD | 63.546 | 0.2507 | -4.06% | 2.45x |
| 3 | ALGO/USD | 60.782 | 0.10505 | +1.26% | 8.97x |
| 4 | MON/USD | 57.925 | 0.0091 | +0.00% | 1.06x |
| 5 | RIVER/USD | 54.745 | 1.3823 | +0.12% | 1.40x |
| 6 | NIGHT/USD | 48.753 | 0.03953 | +0.64% | 1.35x |
| 7 | PEARL/USD | 43.242 | 1.364 | -0.34% | 0.27x |
| 8 | DGAI/USD | 41.763 | 0.71703 | +0.06% | 0.84x |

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

- Persisted scans: 5705; predictions: 54679; observations: 3445153.
- Matured sampled outcomes across 1/6/24/48h: 166981; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52375896097 · **Generation:** 5705 · **Legacy run:** 52375896097
**Main quote time:** 2026-12-28T20:12:06.565344+00:00 · **Legacy report time:** 2026-12-28T20:12:35.239194+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 810.65 | 91.34 | +1.96% | 4.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10505 | 82.07 | +1.26% | 8.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | RIVER/USD ⭐ | 1.3823 | 59.28 | +0.12% | 1.40x | STRONG 75/100 | HIGH 60/100 | Watch |
| 4 | MON/USD | 0.0091 | 58.48 | +0.00% | 1.06x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 5 | ICNT/USD | 0.2507 | 57.73 | -4.06% | 2.45x | MODERATE 49/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | NIGHT/USD ⭐ | 0.03953 | 55.46 | +0.64% | 1.35x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | DGAI/USD | 0.71703 | 40.50 | +0.06% | 0.84x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | PEARL/USD | 1.364 | 34.22 | -0.34% | 0.27x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.58 | 87.69 | +0.40% | 1.38x | 10651 | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD ⭐ | 810.22 | 82.06 | +1.96% | 4.95x | 28008 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.10491 | 73.39 | +1.26% | 8.97x | 6098 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | RIVER/USD ⭐ | 1.3799 | 69.50 | +0.12% | 1.40x | 3309 | STRONG 80/100 | HIGH 60/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03953 | 54.24 | +0.64% | 1.35x | 28729 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, ALGO/USD, RIVER/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
