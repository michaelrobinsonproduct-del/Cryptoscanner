# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T08:41:08.361503+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51922504111
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 11f34005e4780567ce7d5247461cd4de9be0da1a (atomic ledger/results publication)
**Ledger generation:** 5457 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.72976 | 65.512 | 60.880 | +3.47% | +0.68% | 1.12x | 14.5 | 2026-12-26T08:41:05.119145+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 2 | CC/USD | 0.09085 | 63.477 | 53.696 | +2.41% | +0.77% | 1.59x | 6.6 | 2026-12-26T08:41:05.119145+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.106433 | 40.352 | 50.252 | +1.58% | -0.08% | 0.05x | 0.1 | 2026-12-26T08:41:05.119145+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | WLD/USD | 0.2619 | 29.309 | 33.571 | +0.50% | +0.65% | 0.25x | 7.7 | 2026-12-26T08:41:05.119145+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | DCR/USD | 7.634 | 26.522 | 26.880 | +0.38% | -0.21% | 1.07x | 13.1 | 2026-12-26T08:41:05.119145+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 60.880 | 0.72976 | +0.68% | 1.12x |
| 2 | CC/USD | 53.696 | 0.09085 | +0.77% | 1.59x |
| 3 | CAP/USD | 50.252 | 0.106433 | -0.08% | 0.05x |
| 4 | WLD/USD | 33.571 | 0.2619 | +0.65% | 0.25x |
| 5 | DCR/USD | 26.880 | 7.634 | -0.21% | 1.07x |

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

- Persisted scans: 5457; predictions: 52943; observations: 3295381.
- Matured sampled outcomes across 1/6/24/48h: 159063; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51922504111 · **Generation:** 5457 · **Legacy run:** 51922504111
**Main quote time:** 2026-12-26T08:41:08.361503+00:00 · **Legacy report time:** 2026-12-26T08:41:33.349654+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.72976 | 65.51 | +0.68% | 1.12x | STRONG 73/100 | HIGH 68/100 | Watch |
| 2 | CC/USD ⭐ | 0.09085 | 63.48 | +0.77% | 1.59x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | CAP/USD | 0.106433 | 40.35 | -0.08% | 0.05x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | WLD/USD | 0.2619 | 29.31 | +0.65% | 0.25x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 5 | DCR/USD | 7.634 | 26.52 | -0.21% | 1.07x | WEAK 18/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.7265 | 68.93 | +0.68% | 1.12x | 39550 | MODERATE 69/100 | VERY_HIGH 74/100 | Watch |
| 2 | CC/USD ⭐ | 0.09085 | 63.51 | +0.77% | 1.59x | 10438 | STRONG 87/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** DGAI/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
