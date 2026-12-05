# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T13:15:30.249049+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47523466793
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 30f6d38e18a6c74abdef90e1a4cbd2dad68594fd (atomic ledger/results publication)
**Ledger generation:** 3128 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 21.77 | 71.791 | 58.736 | +0.70% | +0.85% | 1.88x | 2.3 | 2026-12-05T13:15:28.121391+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ASTER/USD | 0.35637 | 65.841 | 65.266 | +4.68% | -0.05% | 1.08x | 14.6 | 2026-12-05T13:15:28.121391+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | CT/USD | 0.1301 | 58.459 | 57.724 | +4.83% | -1.14% | 1.64x | 15.4 | 2026-12-05T13:15:28.121391+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 4 | BILL/USD | 0.003314 | 55.740 | 57.643 | +4.21% | -0.72% | 1.17x | 9.1 | 2026-12-05T13:15:28.121391+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | TON/USD | 0.703 | 54.487 | 49.204 | +2.33% | +1.30% | 0.88x | 14.4 | 2026-12-05T13:15:28.121391+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SKY/USD | 0.0405 | 43.483 | 36.740 | +1.25% | -1.65% | 11.25x | 14.9 | 2026-12-05T13:15:28.121391+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PI/USD | 0.04566 | 37.385 | 27.408 | +0.31% | +0.51% | 1.75x | 11.0 | 2026-12-05T13:15:28.121391+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 65.266 | 0.35637 | -0.05% | 1.08x |
| 2 | VVV/USD | 58.736 | 21.77 | +0.85% | 1.88x |
| 3 | CT/USD | 57.724 | 0.1301 | -1.14% | 1.64x |
| 4 | BILL/USD | 57.643 | 0.003314 | -0.72% | 1.17x |
| 5 | TON/USD | 49.204 | 0.703 | +1.30% | 0.88x |
| 6 | SKY/USD | 36.740 | 0.0405 | -1.65% | 11.25x |
| 7 | PI/USD | 27.408 | 0.04566 | +0.51% | 1.75x |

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

- Persisted scans: 3128; predictions: 28511; observations: 1897042.
- Matured sampled outcomes across 1/6/24/48h: 78853; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47523466793 · **Generation:** 3128 · **Legacy run:** 47523466793
**Main quote time:** 2026-12-05T13:15:30.249049+00:00 · **Legacy report time:** 2026-12-05T13:16:03.206499+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 21.77 | 71.79 | +0.85% | 1.88x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | ASTER/USD | 0.35637 | 65.84 | -0.05% | 1.08x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 3 | CT/USD | 0.1301 | 58.46 | -1.14% | 1.64x | WEAK 44/100 | VERY_HIGH 83/100 | Watch |
| 4 | BILL/USD | 0.003314 | 55.74 | -0.72% | 1.17x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 5 | TON/USD | 0.703 | 54.49 | +1.30% | 0.88x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 6 | SKY/USD | 0.0405 | 43.48 | -1.65% | 11.25x | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PI/USD ⭐ | 0.04566 | 37.39 | +0.51% | 1.75x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 21.835 | 55.06 | +0.85% | 1.88x | 15826 | STRONG 78/100 | HIGH 61/100 | Consider small entry |
| 2 | PI/USD ⭐ | 0.04573 | 36.21 | +0.51% | 1.75x | 2337 | STRONG 73/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, PI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
