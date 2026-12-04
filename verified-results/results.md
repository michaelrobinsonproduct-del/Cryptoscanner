# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T06:29:30.323097+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47281083219
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 48fbc73792c356fadf5308d58e7526db17a85f4e (atomic ledger/results publication)
**Ledger generation:** 2962 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 6.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09691 | 76.660 | 72.255 | +3.13% | +0.96% | 0.96x | 9.3 | 2026-12-04T06:29:28.052630+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.589 | 58.239 | 58.663 | +2.11% | -0.26% | 1.09x | 3.8 | 2026-12-04T06:29:28.052630+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TRIA/USD | 0.00254 | 40.845 | 23.532 | +1.24% | +0.79% | 2.33x | 31.6 | 2026-12-04T06:29:28.052630+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | WIF/USD | 0.1363 | 39.358 | 31.573 | +0.96% | +0.52% | 1.52x | 14.7 | 2026-12-04T06:29:28.052630+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 72.255 | 0.09691 | +0.96% | 0.96x |
| 2 | PEARL/USD | 58.663 | 1.589 | -0.26% | 1.09x |
| 3 | WIF/USD | 31.573 | 0.1363 | +0.52% | 1.52x |
| 4 | TRIA/USD | 23.532 | 0.00254 | +0.79% | 2.33x |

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

- Persisted scans: 2962; predictions: 27068; observations: 1796819.
- Matured sampled outcomes across 1/6/24/48h: 74556; gap abstentions: 29514. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47281083219 · **Generation:** 2962 · **Legacy run:** 47281083219
**Main quote time:** 2026-12-04T06:29:30.323097+00:00 · **Legacy report time:** 2026-12-04T06:30:22.807046+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09691 | 76.66 | +0.96% | 0.96x | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | PEARL/USD | 1.589 | 58.24 | -0.26% | 1.09x | WEAK 39/100 | HIGH 68/100 | Watch |
| 3 | TRIA/USD ⭐ | 0.00254 | 40.85 | +0.79% | 2.33x | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 4 | WIF/USD ⭐ | 0.1363 | 39.36 | +0.52% | 1.52x | STRONG 70/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09699 | 81.46 | +1.03% | 1.70x | 54832 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | CT/USD | 0.147 | 73.02 | +0.48% | 1.76x | 3268 | STRONG 82/100 | HIGH 60/100 | Consider small entry |
| 3 | TRIA/USD ⭐ | 0.00253 | 37.77 | +0.12% | 2.24x | 2786 | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |
| 4 | WIF/USD ⭐ | 0.1364 | 37.41 | +0.81% | 1.84x | 2102 | STRONG 74/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ALGO/USD, TRIA/USD, WIF/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
