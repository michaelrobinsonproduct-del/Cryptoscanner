# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T05:53:04.605850+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52064478241
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 94063da1471a91b8a46e5e3d8935a436d8bb7aaf (atomic ledger/results publication)
**Ledger generation:** 5544 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0645 | 94.135 | 66.225 | +5.72% | +2.58% | 6.40x | 20.2 | 2026-12-27T05:53:00.141913+00:00 | Not calibrated | STRONG 92/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.2409 | 62.896 | 46.036 | +2.55% | +0.37% | 2.65x | 8.1 | 2026-12-27T05:53:00.141913+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 3 | ZEC/USD | 808.57 | 59.511 | 58.119 | +0.61% | +0.04% | 1.12x | 2.4 | 2026-12-27T05:53:00.141913+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03911 | 52.160 | 51.584 | +2.01% | -0.05% | 1.08x | 2.6 | 2026-12-27T05:53:00.141913+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10752 | 44.835 | 46.216 | +1.28% | +0.72% | 0.50x | 6.5 | 2026-12-27T05:53:00.141913+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.6966 | 42.038 | 43.352 | +1.09% | -0.16% | 0.95x | 15.0 | 2026-12-27T05:53:00.141913+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 66.225 | 0.0645 | +2.58% | 6.40x |
| 2 | ZEC/USD | 58.119 | 808.57 | +0.04% | 1.12x |
| 3 | NIGHT/USD | 51.584 | 0.03911 | -0.05% | 1.08x |
| 4 | ALGO/USD | 46.216 | 0.10752 | +0.72% | 0.50x |
| 5 | RIVER/USD | 46.036 | 1.2409 | +0.37% | 2.65x |
| 6 | DGAI/USD | 43.352 | 0.6966 | -0.16% | 0.95x |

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

- Persisted scans: 5544; predictions: 53420; observations: 3347872.
- Matured sampled outcomes across 1/6/24/48h: 162029; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52064478241 · **Generation:** 5544 · **Legacy run:** 52064478241
**Main quote time:** 2026-12-27T05:53:04.605850+00:00 · **Legacy report time:** 2026-12-27T05:53:37.438859+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0645 | 94.14 | +2.58% | 6.40x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.2409 | 62.90 | +0.37% | 2.65x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 3 | ZEC/USD | 808.57 | 59.51 | +0.04% | 1.12x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 4 | NIGHT/USD | 0.03911 | 52.16 | -0.05% | 1.08x | WEAK 36/100 | HIGH 68/100 | Watch |
| 5 | ALGO/USD | 0.10752 | 44.84 | +0.72% | 0.50x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 6 | DGAI/USD | 0.6966 | 42.04 | -0.16% | 0.95x | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06455 | 89.52 | +2.58% | 6.40x | 5589 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 1.2416 | 57.95 | +0.37% | 2.65x | 2109 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 3 | CC/USD | 0.09047 | 39.50 | +0.24% | 1.24x | 5678 | MODERATE 55/100 | HIGH 67/100 | Watch |

**Same-run overlap:** STRK/USD, RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
