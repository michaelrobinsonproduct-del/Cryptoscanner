# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T14:57:10.132513+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52319076996
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8ef40265ff46f547649a2729a613462fc2f4887c (atomic ledger/results publication)
**Ledger generation:** 5680 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.4246 | 72.033 | 66.486 | +7.03% | +0.88% | 1.11x | 22.4 | 2026-12-28T14:57:05.405763+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.1038 | 62.281 | 48.003 | +1.56% | -0.14% | 2.98x | 9.6 | 2026-12-28T14:57:05.405763+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 33.043 | 58.307 | 66.240 | +2.66% | -0.37% | 0.39x | 6.1 | 2026-12-28T14:57:05.405763+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | AKE/USD | 0.00037851 | 54.152 | 61.175 | +7.04% | +0.25% | 0.17x | 30.4 | 2026-12-28T14:57:05.405763+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.103331 | 46.628 | 50.862 | +2.05% | +0.75% | 0.20x | 4.5 | 2026-12-28T14:57:05.405763+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | MON/USD | 0.00899 | 43.288 | 46.297 | +2.39% | +0.22% | 0.59x | 11.1 | 2026-12-28T14:57:05.405763+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71571 | 31.688 | 35.346 | +0.39% | -0.32% | 0.79x | 21.1 | 2026-12-28T14:57:05.405763+00:00 | Not calibrated | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | USELESS/USD | 0.11368 | 24.529 | 32.335 | +0.34% | +0.08% | 0.18x | 21.1 | 2026-12-28T14:57:05.405763+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 66.486 | 1.4246 | +0.88% | 1.11x |
| 2 | VVV/USD | 66.240 | 33.043 | -0.37% | 0.39x |
| 3 | AKE/USD | 61.175 | 0.00037851 | +0.25% | 0.17x |
| 4 | CAP/USD | 50.862 | 0.103331 | +0.75% | 0.20x |
| 5 | ALGO/USD | 48.003 | 0.1038 | -0.14% | 2.98x |
| 6 | MON/USD | 46.297 | 0.00899 | +0.22% | 0.59x |
| 7 | DGAI/USD | 35.346 | 0.71571 | -0.32% | 0.79x |
| 8 | USELESS/USD | 32.335 | 0.11368 | +0.08% | 0.18x |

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

- Persisted scans: 5680; predictions: 54506; observations: 3430035.
- Matured sampled outcomes across 1/6/24/48h: 166314; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52319076996 · **Generation:** 5680 · **Legacy run:** 52319076996
**Main quote time:** 2026-12-28T14:57:10.132513+00:00 · **Legacy report time:** 2026-12-28T14:57:46.149222+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.4246 | 72.03 | +0.88% | 1.11x | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 2 | ALGO/USD | 0.1038 | 62.28 | -0.14% | 2.98x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 33.043 | 58.31 | -0.37% | 0.39x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | AKE/USD | 0.00037851 | 54.15 | +0.25% | 0.17x | MODERATE 47/100 | EXTREME 94/100 | Do nothing |
| 5 | CAP/USD | 0.103331 | 46.63 | +0.75% | 0.20x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | MON/USD | 0.00899 | 43.29 | +0.22% | 0.59x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 7 | DGAI/USD | 0.71571 | 31.69 | -0.32% | 0.79x | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | USELESS/USD | 0.11368 | 24.53 | +0.08% | 0.18x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.4286 | 74.72 | +0.88% | 1.11x | 3277 | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
