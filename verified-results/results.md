# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T14:54:59.356850+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50825495145
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9104a22d9738d839cfa55af8ebc46d01385c4a04 (atomic ledger/results publication)
**Ledger generation:** 4892 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AUD/USD | 0.6484 | 54.967 | 39.913 | +0.31% | +0.01% | 20.93x | 1.4 | 2026-12-21T14:54:56.429439+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ENSO/USD | 0.3213 | 44.486 | 44.343 | +3.01% | -0.62% | 1.32x | 15.6 | 2026-12-21T14:54:56.429439+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | DRIFT/USD | 0.006009 | 39.688 | 39.757 | +1.83% | +0.66% | 0.67x | 8.3 | 2026-12-21T14:54:56.429439+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6782 | 30.662 | 33.165 | +1.62% | -0.31% | 0.90x | 20.7 | 2026-12-21T14:54:56.429439+00:00 | Not calibrated | WEAK 10/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.07641 | 27.971 | 31.795 | +0.39% | -0.07% | 0.65x | 6.5 | 2026-12-21T14:54:56.429439+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00040036 | 16.416 | 20.742 | +1.11% | +0.69% | 0.22x | 36.6 | 2026-12-21T14:54:56.429439+00:00 | Not calibrated | WEAK 23/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 44.343 | 0.3213 | -0.62% | 1.32x |
| 2 | AUD/USD | 39.913 | 0.6484 | +0.01% | 20.93x |
| 3 | DRIFT/USD | 39.757 | 0.006009 | +0.66% | 0.67x |
| 4 | PROS/USD | 33.165 | 0.6782 | -0.31% | 0.90x |
| 5 | CC/USD | 31.795 | 0.07641 | -0.07% | 0.65x |
| 6 | AKE/USD | 20.742 | 0.00040036 | +0.69% | 0.22x |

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

- Persisted scans: 4892; predictions: 47872; observations: 2955888.
- Matured sampled outcomes across 1/6/24/48h: 141074; gap abstentions: 47617. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50825495145 · **Generation:** 4892 · **Legacy run:** 50825495145
**Main quote time:** 2026-12-21T14:54:59.356850+00:00 · **Legacy report time:** 2026-12-21T14:55:43.986685+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AUD/USD | 0.6484 | 54.97 | +0.01% | 20.93x | STRONG 72/100 | HIGH 55/100 | Watch |
| 2 | ENSO/USD ⭐ | 0.3213 | 44.49 | -0.62% | 1.32x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |
| 3 | DRIFT/USD | 0.006009 | 39.69 | +0.66% | 0.67x | MODERATE 50/100 | VERY_HIGH 82/100 | Watch |
| 4 | PROS/USD | 0.6782 | 30.66 | -0.31% | 0.90x | WEAK 10/100 | EXTREME 85/100 | Do nothing |
| 5 | CC/USD | 0.07641 | 27.97 | -0.07% | 0.65x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | AKE/USD | 0.00040036 | 16.42 | +0.69% | 0.22x | WEAK 23/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD ⭐ | 0.3213 | 62.97 | +0.16% | 1.29x | 3250 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ENSO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
