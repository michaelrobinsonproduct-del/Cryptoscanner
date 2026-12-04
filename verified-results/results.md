# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T04:34:06.398022+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47266951939
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 68728d20f80d51f7fb3615db144b4496efb585b8 (atomic ledger/results publication)
**Ledger generation:** 2951 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09517 | 62.613 | 59.729 | +1.28% | +0.99% | 0.80x | 8.4 | 2026-12-04T04:34:01.876280+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.5728 | 47.392 | 48.024 | +1.07% | +0.57% | 0.65x | 14.6 | 2026-12-04T04:34:01.876280+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TRIA/USD | 0.00256 | 42.068 | 27.286 | +2.03% | +1.75% | 1.60x | 35.3 | 2026-12-04T04:34:01.876280+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | CT/USD | 0.1455 | 36.024 | 39.915 | +2.61% | +0.69% | 0.27x | 20.6 | 2026-12-04T04:34:01.876280+00:00 | Not calibrated | WEAK 38/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | WIF/USD | 0.1355 | 27.153 | 31.169 | +0.37% | +0.22% | 0.49x | 7.4 | 2026-12-04T04:34:01.876280+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 59.729 | 0.09517 | +0.99% | 0.80x |
| 2 | PEARL/USD | 48.024 | 1.5728 | +0.57% | 0.65x |
| 3 | CT/USD | 39.915 | 0.1455 | +0.69% | 0.27x |
| 4 | WIF/USD | 31.169 | 0.1355 | +0.22% | 0.49x |
| 5 | TRIA/USD | 27.286 | 0.00256 | +1.75% | 1.60x |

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

- Persisted scans: 2951; predictions: 27018; observations: 1790120.
- Matured sampled outcomes across 1/6/24/48h: 74360; gap abstentions: 29260. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47266951939 · **Generation:** 2951 · **Legacy run:** 47266951939
**Main quote time:** 2026-12-04T04:34:06.398022+00:00 · **Legacy report time:** 2026-12-04T04:34:55.255496+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09517 | 62.61 | +0.99% | 0.80x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 2 | PEARL/USD | 1.5728 | 47.39 | +0.57% | 0.65x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 3 | TRIA/USD ⭐ | 0.00256 | 42.07 | +1.75% | 1.60x | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |
| 4 | CT/USD | 0.1455 | 36.02 | +0.69% | 0.27x | WEAK 38/100 | EXTREME 87/100 | Do nothing |
| 5 | WIF/USD | 0.1355 | 27.15 | +0.22% | 0.49x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRIA/USD ⭐ | 0.00256 | 54.47 | +1.75% | 1.60x | 2786 | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** TRIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
