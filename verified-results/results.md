# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T17:01:45.769479+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52140920776
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a3b6b3069a156e9cb5839e157438cdd6e627bbb8 (atomic ledger/results publication)
**Ledger generation:** 5590 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.3152 | 71.557 | 65.363 | +8.69% | +2.51% | 0.36x | 23.7 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 87/100 | Do nothing | WATCH |
| 2 | DGAI/USD | 0.71082 | 65.767 | 64.256 | +3.15% | +0.25% | 1.03x | 2.0 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XBT/USD | 49851.1 | 60.339 | 62.842 | +1.12% | -0.09% | 0.79x | 0.0 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XMR/USD | 395.19 | 56.293 | 60.364 | +1.56% | +0.56% | 0.31x | 11.1 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003269 | 56.185 | 61.407 | +4.47% | +0.52% | 0.22x | 9.2 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | ETH/USD | 1593.15 | 55.474 | 61.635 | +0.95% | -0.03% | 0.40x | 0.1 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.03939 | 55.444 | 59.743 | +2.74% | +0.05% | 0.54x | 2.5 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LTC/USD | 42.45 | 53.726 | 49.501 | +0.64% | -0.12% | 1.48x | 2.4 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 60.55 | 53.512 | 61.534 | +1.05% | -0.07% | 0.23x | 1.7 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ZEC/USD | 810.25 | 49.895 | 58.351 | +0.82% | -0.09% | 0.20x | 4.8 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5724 | 39.558 | 44.687 | +0.39% | +0.02% | 0.48x | 1.7 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286922 | 37.234 | 36.916 | +0.42% | -0.01% | 1.04x | 0.5 | 2026-12-27T17:01:39.966130+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 65.363 | 1.3152 | +2.51% | 0.36x |
| 2 | DGAI/USD | 64.256 | 0.71082 | +0.25% | 1.03x |
| 3 | XBT/USD | 62.842 | 49851.1 | -0.09% | 0.79x |
| 4 | ETH/USD | 61.635 | 1593.15 | -0.03% | 0.40x |
| 5 | SOL/USD | 61.534 | 60.55 | -0.07% | 0.23x |
| 6 | PUMP/USD | 61.407 | 0.003269 | +0.52% | 0.22x |
| 7 | XMR/USD | 60.364 | 395.19 | +0.56% | 0.31x |
| 8 | NIGHT/USD | 59.743 | 0.03939 | +0.05% | 0.54x |
| 9 | ZEC/USD | 58.351 | 810.25 | -0.09% | 0.20x |
| 10 | LTC/USD | 49.501 | 42.45 | -0.12% | 1.48x |
| 11 | SUI/USD | 44.687 | 0.5724 | +0.02% | 0.48x |
| 12 | TRX/USD | 36.916 | 0.286922 | -0.01% | 1.04x |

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

- Persisted scans: 5590; predictions: 53952; observations: 3375655.
- Matured sampled outcomes across 1/6/24/48h: 163623; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52140920776 · **Generation:** 5590 · **Legacy run:** 52140920776
**Main quote time:** 2026-12-27T17:01:45.769479+00:00 · **Legacy report time:** 2026-12-27T17:02:17.338147+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.3152 | 71.56 | +2.51% | 0.36x | MODERATE 56/100 | EXTREME 87/100 | Do nothing |
| 2 | DGAI/USD ⭐ | 0.71082 | 65.77 | +0.25% | 1.03x | STRONG 78/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD | 49851.1 | 60.34 | -0.09% | 0.79x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | XMR/USD | 395.19 | 56.29 | +0.56% | 0.31x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 5 | PUMP/USD | 0.003269 | 56.18 | +0.52% | 0.22x | MODERATE 58/100 | VERY_HIGH 75/100 | Watch |
| 6 | ETH/USD | 1593.15 | 55.47 | -0.03% | 0.40x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | NIGHT/USD | 0.03939 | 55.44 | +0.05% | 0.54x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | LTC/USD | 42.45 | 53.73 | -0.12% | 1.48x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 60.55 | 53.51 | -0.07% | 0.23x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ZEC/USD | 810.25 | 49.90 | -0.09% | 0.20x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.5724 | 39.56 | +0.02% | 0.48x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.286922 | 37.23 | -0.01% | 1.04x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.71068 | 68.34 | +0.25% | 1.03x | 37980 | MODERATE 69/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
