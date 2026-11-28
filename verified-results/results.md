# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T21:02:48.924287+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46189232640
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** f0fe326022e582c93968351fb4b8b1d50201cb20 (atomic ledger/results publication)
**Ledger generation:** 2206 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MNT/USD | 0.3925 | 84.263 | 70.869 | +6.60% | +0.05% | 2.31x | 10.2 | 2026-11-28T21:02:45.361421+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05206 | 70.830 | 73.663 | +3.62% | -0.31% | 0.87x | 9.6 | 2026-11-28T21:02:45.361421+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 417.78 | 61.837 | 58.799 | +2.58% | +0.82% | 0.89x | 28.5 | 2026-11-28T21:02:45.361421+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | BCH/USD | 210.58 | 61.602 | 44.499 | +1.73% | +0.42% | 4.53x | 5.2 | 2026-11-28T21:02:45.361421+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1034 | 56.772 | 33.389 | +1.08% | +1.68% | 8.68x | 9.6 | 2026-11-28T21:02:45.361421+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 6 | VVV/USD | 26.441 | 52.332 | 56.226 | +2.69% | +0.56% | 0.33x | 7.6 | 2026-11-28T21:02:45.361421+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CC/USD | 0.07485 | 33.769 | 38.770 | +0.94% | +0.21% | 0.39x | 5.3 | 2026-11-28T21:02:45.361421+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00110442 | 29.765 | 30.346 | +1.65% | -0.40% | 1.14x | 30.6 | 2026-11-28T21:02:45.361421+00:00 | Not calibrated | WEAK 15/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 73.663 | 0.05206 | -0.31% | 0.87x |
| 2 | MNT/USD | 70.869 | 0.3925 | +0.05% | 2.31x |
| 3 | XMR/USD | 58.799 | 417.78 | +0.82% | 0.89x |
| 4 | VVV/USD | 56.226 | 26.441 | +0.56% | 0.33x |
| 5 | BCH/USD | 44.499 | 210.58 | +0.42% | 4.53x |
| 6 | CC/USD | 38.770 | 0.07485 | +0.21% | 0.39x |
| 7 | PONS/USD | 33.389 | 0.1034 | +1.68% | 8.68x |
| 8 | AKE/USD | 30.346 | 0.00110442 | -0.40% | 1.14x |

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

- Persisted scans: 2206; predictions: 19474; observations: 1335916.
- Matured sampled outcomes across 1/6/24/48h: 47634; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46189232640 · **Generation:** 2206 · **Legacy run:** 46189232640
**Main quote time:** 2026-11-28T21:02:48.924287+00:00 · **Legacy report time:** 2026-11-28T21:03:31.319255+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MNT/USD ⭐ | 0.3925 | 84.26 | +0.05% | 2.31x | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 2 | NIGHT/USD | 0.05206 | 70.83 | -0.31% | 0.87x | WEAK 40/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD | 417.78 | 61.84 | +0.82% | 0.89x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 4 | BCH/USD ⭐ | 210.58 | 61.60 | +0.42% | 4.53x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 5 | PONS/USD ⭐ | 0.1034 | 56.77 | +1.68% | 8.68x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 6 | VVV/USD | 26.441 | 52.33 | +0.56% | 0.33x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 7 | CC/USD | 0.07485 | 33.77 | +0.21% | 0.39x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 8 | AKE/USD | 0.00110442 | 29.77 | -0.40% | 1.14x | WEAK 15/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MNT/USD ⭐ | 0.3926 | 62.86 | +0.05% | 2.31x | 1064 | STRONG 81/100 | VERY_HIGH 73/100 | Watch |
| 2 | BCH/USD ⭐ | 210.77 | 53.00 | +0.42% | 4.53x | 2265 | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 3 | PONS/USD ⭐ | 0.104 | 51.68 | +1.68% | 8.68x | 2197 | STRONG 86/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** MNT/USD, BCH/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
