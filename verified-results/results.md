# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T16:37:44.322626+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52338078768
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 55a97427f2e2e36c81055d33b0e24476c24d84c5 (atomic ledger/results publication)
**Ledger generation:** 5689 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.646 | 75.551 | 81.853 | +4.53% | -0.29% | 0.52x | 6.8 | 2026-12-28T16:37:41.433716+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | MON/USD | 0.00909 | 69.443 | 54.649 | +3.53% | +0.78% | 2.09x | 11.0 | 2026-12-28T16:37:41.433716+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.4323 | 65.418 | 73.139 | +7.61% | -1.48% | 0.97x | 9.1 | 2026-12-28T16:37:41.433716+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | AKE/USD | 0.0003683 | 52.805 | 46.150 | +4.16% | +1.16% | 1.08x | 28.7 | 2026-12-28T16:37:41.433716+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10321 | 44.086 | 45.231 | +0.98% | -0.04% | 0.91x | 6.8 | 2026-12-28T16:37:41.433716+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | SKY/USD | 0.04426 | 37.370 | 33.060 | +0.48% | -0.05% | 1.45x | 6.8 | 2026-12-28T16:37:41.433716+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 7 | JTO/USD | 0.16473 | 31.365 | 37.573 | +1.84% | -0.01% | 0.38x | 12.2 | 2026-12-28T16:37:41.433716+00:00 | Not calibrated | WEAK 16/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | GWEI/USD | 0.016687 | 19.641 | 33.227 | +1.04% | -1.01% | 0.15x | 10.8 | 2026-12-28T16:37:41.433716+00:00 | Not calibrated | WEAK 10/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 81.853 | 33.646 | -0.29% | 0.52x |
| 2 | RIVER/USD | 73.139 | 1.4323 | -1.48% | 0.97x |
| 3 | MON/USD | 54.649 | 0.00909 | +0.78% | 2.09x |
| 4 | AKE/USD | 46.150 | 0.0003683 | +1.16% | 1.08x |
| 5 | ALGO/USD | 45.231 | 0.10321 | -0.04% | 0.91x |
| 6 | JTO/USD | 37.573 | 0.16473 | -0.01% | 0.38x |
| 7 | GWEI/USD | 33.227 | 0.016687 | -1.01% | 0.15x |
| 8 | SKY/USD | 33.060 | 0.04426 | -0.05% | 1.45x |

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

- Persisted scans: 5689; predictions: 54581; observations: 3435480.
- Matured sampled outcomes across 1/6/24/48h: 166535; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52338078768 · **Generation:** 5689 · **Legacy run:** 52338078768
**Main quote time:** 2026-12-28T16:37:44.322626+00:00 · **Legacy report time:** 2026-12-28T16:38:17.503829+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.646 | 75.55 | -0.29% | 0.52x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 2 | MON/USD ⭐ | 0.00909 | 69.44 | +0.78% | 2.09x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 3 | RIVER/USD | 1.4323 | 65.42 | -1.48% | 0.97x | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | AKE/USD ⭐ | 0.0003683 | 52.81 | +1.16% | 1.08x | MODERATE 61/100 | EXTREME 86/100 | Do nothing |
| 5 | ALGO/USD | 0.10321 | 44.09 | -0.04% | 0.91x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 6 | SKY/USD | 0.04426 | 37.37 | -0.05% | 1.45x | WEAK 39/100 | HIGH 66/100 | Watch |
| 7 | JTO/USD | 0.16473 | 31.37 | -0.01% | 0.38x | WEAK 16/100 | EXTREME 94/100 | Do nothing |
| 8 | GWEI/USD | 0.016687 | 19.64 | -1.01% | 0.15x | WEAK 10/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.0003683 | 74.65 | +1.16% | 1.08x | 3509 | STRONG 72/100 | EXTREME 86/100 | Do nothing |
| 2 | MON/USD ⭐ | 0.00907 | 71.60 | +0.78% | 2.09x | 3903 | STRONG 91/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MON/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
