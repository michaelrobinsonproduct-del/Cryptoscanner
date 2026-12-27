# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T15:30:55.064088+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52129773990
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 534144e7070ae7a25187b251a93b70e3c539824d (atomic ledger/results publication)
**Ledger generation:** 5583 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003224 | 73.192 | 50.619 | +3.04% | +1.51% | 2.85x | 9.3 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 391.33 | 68.656 | 55.033 | +0.57% | -0.28% | 4.08x | 7.9 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 60.69 | 65.715 | 63.171 | +1.28% | +0.23% | 1.14x | 1.6 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71197 | 65.326 | 60.068 | +3.32% | +0.65% | 1.20x | 12.5 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 49924.5 | 65.314 | 63.884 | +1.27% | +0.26% | 1.01x | 0.0 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ZEC/USD | 811.22 | 63.967 | 60.432 | +0.94% | +0.25% | 1.23x | 2.3 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1596.11 | 58.661 | 62.322 | +1.14% | +0.14% | 0.56x | 1.3 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LTC/USD | 42.75 | 54.658 | 53.994 | +1.35% | -0.05% | 1.09x | 2.3 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03941 | 50.973 | 59.002 | +2.79% | +0.05% | 0.17x | 2.5 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | UNI/USD | 4.6127 | 50.218 | 51.923 | +1.51% | +0.46% | 0.60x | 6.3 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.787 | 45.527 | 36.764 | +0.56% | +0.23% | 1.76x | 3.5 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5752 | 44.817 | 47.141 | +0.88% | +0.07% | 0.73x | 3.5 | 2026-12-27T15:30:46.639452+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 63.884 | 49924.5 | +0.26% | 1.01x |
| 2 | SOL/USD | 63.171 | 60.69 | +0.23% | 1.14x |
| 3 | ETH/USD | 62.322 | 1596.11 | +0.14% | 0.56x |
| 4 | ZEC/USD | 60.432 | 811.22 | +0.25% | 1.23x |
| 5 | DGAI/USD | 60.068 | 0.71197 | +0.65% | 1.20x |
| 6 | NIGHT/USD | 59.002 | 0.03941 | +0.05% | 0.17x |
| 7 | XMR/USD | 55.033 | 391.33 | -0.28% | 4.08x |
| 8 | LTC/USD | 53.994 | 42.75 | -0.05% | 1.09x |
| 9 | UNI/USD | 51.923 | 4.6127 | +0.46% | 0.60x |
| 10 | PUMP/USD | 50.619 | 0.003224 | +1.51% | 2.85x |
| 11 | SUI/USD | 47.141 | 0.5752 | +0.07% | 0.73x |
| 12 | AVAX/USD | 36.764 | 5.787 | +0.23% | 1.76x |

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

- Persisted scans: 5583; predictions: 53868; observations: 3371427.
- Matured sampled outcomes across 1/6/24/48h: 163344; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52129773990 · **Generation:** 5583 · **Legacy run:** 52129773990
**Main quote time:** 2026-12-27T15:30:55.064088+00:00 · **Legacy report time:** 2026-12-27T15:31:19.236790+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003224 | 73.19 | +1.51% | 2.85x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XMR/USD | 391.33 | 68.66 | -0.28% | 4.08x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD ⭐ | 60.69 | 65.72 | +0.23% | 1.14x | STRONG 78/100 | HIGH 62/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.71197 | 65.33 | +0.65% | 1.20x | STRONG 73/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD ⭐ | 49924.5 | 65.31 | +0.26% | 1.01x | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | ZEC/USD ⭐ | 811.22 | 63.97 | +0.25% | 1.23x | STRONG 77/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1596.11 | 58.66 | +0.14% | 0.56x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | LTC/USD | 42.75 | 54.66 | -0.05% | 1.09x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | NIGHT/USD | 0.03941 | 50.97 | +0.05% | 0.17x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 10 | UNI/USD | 4.6127 | 50.22 | +0.46% | 0.60x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 11 | AVAX/USD | 5.787 | 45.53 | +0.23% | 1.76x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 12 | SUI/USD | 0.5752 | 44.82 | +0.07% | 0.73x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003224 | 73.14 | +1.51% | 2.85x | 2381 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.71217 | 72.79 | +0.65% | 1.20x | 37889 | STRONG 71/100 | VERY_HIGH 74/100 | Watch |
| 3 | XBT/USD ⭐ | 49923.5 | 68.01 | +0.26% | 1.01x | 114935 | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 60.68 | 65.17 | +0.23% | 1.14x | 22572 | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD ⭐ | 811.15 | 60.19 | +0.25% | 1.23x | 14809 | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD | 69.6 | 49.63 | +0.23% | 1.59x | 5199 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD, SOL/USD, DGAI/USD, XBT/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
