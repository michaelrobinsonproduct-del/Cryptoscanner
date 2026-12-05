# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T15:10:38.417081+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47534078237
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bd0ea7ee637fd4a413a7c167ec4c13ab422fabcc (atomic ledger/results publication)
**Ledger generation:** 3137 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ASTER/USD | 0.36833 | 93.917 | 81.133 | +8.19% | -0.44% | 2.58x | 8.7 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11387 | 82.492 | 94.286 | +8.17% | -1.91% | 0.78x | 11.4 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 3 | VVV/USD | 22.673 | 75.857 | 84.494 | +4.88% | -0.23% | 0.25x | 9.3 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CT/USD | 0.1345 | 72.033 | 65.559 | +8.38% | +0.22% | 1.54x | 22.3 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | TON/USD | 0.719 | 69.162 | 66.403 | +4.66% | -0.28% | 1.41x | 13.9 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.07184 | 60.375 | 57.384 | +4.97% | -1.37% | 1.99x | 34.9 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 7 | XLM/USD | 0.105591 | 59.479 | 64.730 | +1.78% | +0.08% | 0.44x | 5.5 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | AUD/USD | 0.6579 | 59.219 | 55.065 | +0.26% | +0.01% | 1.41x | 3.5 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04459 | 56.532 | 61.819 | +1.29% | -0.13% | 0.54x | 4.5 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 2.814e-06 | 52.001 | 56.202 | +1.19% | -0.50% | 0.83x | 14.2 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | SKY/USD | 0.0411 | 33.866 | 47.628 | +2.75% | -1.32% | 0.28x | 14.6 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | WEAK 17/100 | EXTREME 91/100 | Do nothing | WATCH |
| 12 | MEGA/USD | 0.03504 | 30.614 | 36.627 | +2.19% | -0.74% | 0.77x | 20.0 | 2026-12-05T15:10:32.516605+00:00 | Not calibrated | WEAK 15/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.286 | 0.11387 | -1.91% | 0.78x |
| 2 | VVV/USD | 84.494 | 22.673 | -0.23% | 0.25x |
| 3 | ASTER/USD | 81.133 | 0.36833 | -0.44% | 2.58x |
| 4 | TON/USD | 66.403 | 0.719 | -0.28% | 1.41x |
| 5 | CT/USD | 65.559 | 0.1345 | +0.22% | 1.54x |
| 6 | XLM/USD | 64.730 | 0.105591 | +0.08% | 0.44x |
| 7 | HBAR/USD | 61.819 | 0.04459 | -0.13% | 0.54x |
| 8 | USELESS/USD | 57.384 | 0.07184 | -1.37% | 1.99x |
| 9 | PEPE/USD | 56.202 | 2.814e-06 | -0.50% | 0.83x |
| 10 | AUD/USD | 55.065 | 0.6579 | +0.01% | 1.41x |
| 11 | SKY/USD | 47.628 | 0.0411 | -1.32% | 0.28x |
| 12 | MEGA/USD | 36.627 | 0.03504 | -0.74% | 0.77x |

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

- Persisted scans: 3137; predictions: 28615; observations: 1902505.
- Matured sampled outcomes across 1/6/24/48h: 79241; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47534078237 · **Generation:** 3137 · **Legacy run:** 47534078237
**Main quote time:** 2026-12-05T15:10:38.417081+00:00 · **Legacy report time:** 2026-12-05T15:11:13.245525+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD | 0.36833 | 93.92 | -0.44% | 2.58x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.11387 | 82.49 | -1.91% | 0.78x | WEAK 41/100 | VERY_HIGH 78/100 | Do nothing |
| 3 | VVV/USD | 22.673 | 75.86 | -0.23% | 0.25x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 4 | CT/USD ⭐ | 0.1345 | 72.03 | +0.22% | 1.54x | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 5 | TON/USD | 0.719 | 69.16 | -0.28% | 1.41x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 6 | USELESS/USD | 0.07184 | 60.38 | -1.37% | 1.99x | WEAK 40/100 | VERY_HIGH 77/100 | Do nothing |
| 7 | XLM/USD | 0.105591 | 59.48 | +0.08% | 0.44x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | AUD/USD | 0.6579 | 59.22 | +0.01% | 1.41x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 9 | HBAR/USD | 0.04459 | 56.53 | -0.13% | 0.54x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEPE/USD | 2.814e-06 | 52.00 | -0.50% | 0.83x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | SKY/USD | 0.0411 | 33.87 | -1.32% | 0.28x | WEAK 17/100 | EXTREME 91/100 | Do nothing |
| 12 | MEGA/USD | 0.03504 | 30.61 | -0.74% | 0.77x | WEAK 15/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1345 | 72.03 | +0.22% | 1.54x | 2422 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
