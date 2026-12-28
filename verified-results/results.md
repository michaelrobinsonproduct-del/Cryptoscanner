# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T14:22:30.716293+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52313762700
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 92444ed8de1a7023138408bacdfad5aba02e3566 (atomic ledger/results publication)
**Ledger generation:** 5677 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.4198 | 65.969 | 67.103 | +6.67% | +0.36% | 0.71x | 21.2 | 2026-12-28T14:22:26.816266+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 2 | VVV/USD | 33.104 | 63.536 | 65.963 | +2.85% | +0.26% | 0.62x | 8.8 | 2026-12-28T14:22:26.816266+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | AKE/USD | 0.00037678 | 55.100 | 59.800 | +6.56% | -0.02% | 0.54x | 33.1 | 2026-12-28T14:22:26.816266+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.10497 | 53.611 | 56.173 | +2.70% | +0.45% | 0.52x | 9.5 | 2026-12-28T14:22:26.816266+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.71663 | 41.293 | 38.519 | +0.52% | +0.56% | 1.00x | 16.6 | 2026-12-28T14:22:26.816266+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 6 | MON/USD | 0.00893 | 38.786 | 41.433 | +1.71% | +0.67% | 0.40x | 11.2 | 2026-12-28T14:22:26.816266+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.1143 | 31.081 | 32.687 | +0.88% | -1.62% | 1.65x | 28.1 | 2026-12-28T14:22:26.816266+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 67.103 | 1.4198 | +0.36% | 0.71x |
| 2 | VVV/USD | 65.963 | 33.104 | +0.26% | 0.62x |
| 3 | AKE/USD | 59.800 | 0.00037678 | -0.02% | 0.54x |
| 4 | ALGO/USD | 56.173 | 0.10497 | +0.45% | 0.52x |
| 5 | MON/USD | 41.433 | 0.00893 | +0.67% | 0.40x |
| 6 | DGAI/USD | 38.519 | 0.71663 | +0.56% | 1.00x |
| 7 | USELESS/USD | 32.687 | 0.1143 | -1.62% | 1.65x |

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

- Persisted scans: 5677; predictions: 54482; observations: 3428220.
- Matured sampled outcomes across 1/6/24/48h: 166258; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52313762700 · **Generation:** 5677 · **Legacy run:** 52313762700
**Main quote time:** 2026-12-28T14:22:30.716293+00:00 · **Legacy report time:** 2026-12-28T14:22:57.268105+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.4198 | 65.97 | +0.36% | 0.71x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 2 | VVV/USD | 33.104 | 63.54 | +0.26% | 0.62x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 3 | AKE/USD | 0.00037678 | 55.10 | -0.02% | 0.54x | WEAK 23/100 | EXTREME 100/100 | Do nothing |
| 4 | ALGO/USD | 0.10497 | 53.61 | +0.45% | 0.52x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 5 | DGAI/USD | 0.71663 | 41.29 | +0.56% | 1.00x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 6 | MON/USD | 0.00893 | 38.79 | +0.67% | 0.40x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 7 | USELESS/USD | 0.1143 | 31.08 | -1.62% | 1.65x | WEAK 26/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
