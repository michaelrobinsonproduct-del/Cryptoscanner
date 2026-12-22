# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T08:47:45.657543+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51013889317
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 53bc4a252f0bb6efc545ab0a50caab7560633ac3 (atomic ledger/results publication)
**Ledger generation:** 4995 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08378 | 81.321 | 65.219 | +4.39% | +1.28% | 1.97x | 4.8 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 45454.8 | 79.656 | 62.098 | +1.02% | +0.51% | 3.54x | 0.0 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ONDO/USD | 0.15353 | 73.040 | 78.821 | +3.96% | -1.17% | 1.00x | 7.8 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.73254 | 64.487 | 62.559 | +3.98% | -0.15% | 1.27x | 18.1 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | WEAK 37/100 | HIGH 67/100 | Watch | WATCH |
| 5 | FUN/USD | 0.00878 | 63.247 | 43.510 | +3.42% | +1.04% | 2.46x | 22.8 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | BNB/USD | 442.79 | 51.449 | 37.104 | +0.41% | +0.27% | 2.30x | 2.9 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 7 | DCR/USD | 7.452 | 48.890 | 42.202 | +2.08% | -0.07% | 1.70x | 6.7 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | KAS/USD | 0.02118 | 45.432 | 38.741 | +1.15% | +0.28% | 1.53x | 9.5 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 9 | BCH/USD | 178.65 | 42.297 | 44.592 | +1.25% | +0.46% | 0.54x | 4.5 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CAP/USD | 0.096558 | 30.732 | 36.594 | +1.10% | -0.26% | 0.54x | 6.1 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | PROS/USD | 0.6691 | 29.347 | 23.450 | +0.48% | +0.15% | 1.51x | 22.5 | 2026-12-22T08:47:38.724791+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 78.821 | 0.15353 | -1.17% | 1.00x |
| 2 | CC/USD | 65.219 | 0.08378 | +1.28% | 1.97x |
| 3 | DGAI/USD | 62.559 | 0.73254 | -0.15% | 1.27x |
| 4 | XBT/USD | 62.098 | 45454.8 | +0.51% | 3.54x |
| 5 | BCH/USD | 44.592 | 178.65 | +0.46% | 0.54x |
| 6 | FUN/USD | 43.510 | 0.00878 | +1.04% | 2.46x |
| 7 | DCR/USD | 42.202 | 7.452 | -0.07% | 1.70x |
| 8 | KAS/USD | 38.741 | 0.02118 | +0.28% | 1.53x |
| 9 | BNB/USD | 37.104 | 442.79 | +0.27% | 2.30x |
| 10 | CAP/USD | 36.594 | 0.096558 | -0.26% | 0.54x |
| 11 | PROS/USD | 23.450 | 0.6691 | +0.15% | 1.51x |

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

- Persisted scans: 4995; predictions: 48600; observations: 3018091.
- Matured sampled outcomes across 1/6/24/48h: 142433; gap abstentions: 48729. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51013889317 · **Generation:** 4995 · **Legacy run:** 51013889317
**Main quote time:** 2026-12-22T08:47:45.657543+00:00 · **Legacy report time:** 2026-12-22T08:48:28.417493+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08378 | 81.32 | +1.28% | 1.97x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 45454.8 | 79.66 | +0.51% | 3.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ONDO/USD | 0.15353 | 73.04 | -1.17% | 1.00x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 4 | DGAI/USD | 0.73254 | 64.49 | -0.15% | 1.27x | WEAK 37/100 | HIGH 67/100 | Watch |
| 5 | FUN/USD ⭐ | 0.00878 | 63.25 | +1.04% | 2.46x | STRONG 87/100 | VERY_HIGH 79/100 | Watch |
| 6 | BNB/USD ⭐ | 442.79 | 51.45 | +0.27% | 2.30x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 7 | DCR/USD | 7.452 | 48.89 | -0.07% | 1.70x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 8 | KAS/USD | 0.02118 | 45.43 | +0.28% | 1.53x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 9 | BCH/USD | 178.65 | 42.30 | +0.46% | 0.54x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | CAP/USD | 0.096558 | 30.73 | -0.26% | 0.54x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | PROS/USD | 0.6691 | 29.35 | +0.15% | 1.51x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08393 | 87.34 | +1.28% | 1.97x | 5427 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 45419.5 | 72.74 | +0.51% | 3.54x | 160902 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FUN/USD ⭐ | 0.00877 | 71.11 | +1.04% | 2.46x | 3946 | STRONG 91/100 | VERY_HIGH 79/100 | Watch |
| 4 | BNB/USD ⭐ | 442.52 | 45.62 | +0.27% | 2.30x | 2693 | STRONG 88/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD, XBT/USD, FUN/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
