# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T04:50:41.163056+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52058450755
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5794162b9f3b2cf4e2188c9a8947001cc866fccc (atomic ledger/results publication)
**Ledger generation:** 5540 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.108504 | 49.265 | 34.624 | +0.27% | -0.07% | 13.15x | 2.9 | 2026-12-27T04:50:36.530912+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03931 | 48.768 | 54.890 | +2.53% | -0.76% | 0.77x | 2.5 | 2026-12-27T04:50:36.530912+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 3 | STRK/USD | 0.0618 | 43.599 | 40.703 | +1.29% | +0.33% | 1.13x | 8.1 | 2026-12-27T04:50:36.530912+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 4 | CC/USD | 0.09062 | 39.614 | 36.606 | +0.38% | +0.56% | 1.02x | 1.1 | 2026-12-27T04:50:36.530912+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 5 | GWEI/USD | 0.01686 | 39.086 | 34.663 | +2.77% | -0.40% | 1.64x | 33.0 | 2026-12-27T04:50:36.530912+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 6 | DGAI/USD | 0.69871 | 38.104 | 36.584 | +1.40% | +0.11% | 1.10x | 33.0 | 2026-12-27T04:50:36.530912+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 54.890 | 0.03931 | -0.76% | 0.77x |
| 2 | STRK/USD | 40.703 | 0.0618 | +0.33% | 1.13x |
| 3 | CC/USD | 36.606 | 0.09062 | +0.56% | 1.02x |
| 4 | DGAI/USD | 36.584 | 0.69871 | +0.11% | 1.10x |
| 5 | GWEI/USD | 34.663 | 0.01686 | -0.40% | 1.64x |
| 6 | CAP/USD | 34.624 | 0.108504 | -0.07% | 13.15x |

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

- Persisted scans: 5540; predictions: 53393; observations: 3345456.
- Matured sampled outcomes across 1/6/24/48h: 161910; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52058450755 · **Generation:** 5540 · **Legacy run:** 52058450755
**Main quote time:** 2026-12-27T04:50:41.163056+00:00 · **Legacy report time:** 2026-12-27T04:51:02.571352+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.108504 | 49.26 | -0.07% | 13.15x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 2 | NIGHT/USD | 0.03931 | 48.77 | -0.76% | 0.77x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 3 | STRK/USD ⭐ | 0.0618 | 43.60 | +0.33% | 1.13x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 4 | CC/USD ⭐ | 0.09062 | 39.61 | +0.56% | 1.02x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 5 | GWEI/USD | 0.01686 | 39.09 | -0.40% | 1.64x | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing |
| 6 | DGAI/USD ⭐ | 0.69871 | 38.10 | +0.11% | 1.10x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.69883 | 47.68 | +0.11% | 1.10x | 36447 | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 2 | STRK/USD ⭐ | 0.06176 | 46.93 | +0.33% | 1.13x | 5346 | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | CC/USD ⭐ | 0.09062 | 43.78 | +0.56% | 1.02x | 5750 | MODERATE 67/100 | HIGH 67/100 | Watch |

**Same-run overlap:** STRK/USD, CC/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
