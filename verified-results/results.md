# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T20:41:06.617087+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51844312658
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0fa4615fea41aa497df228d52174a90f426402c4 (atomic ledger/results publication)
**Ledger generation:** 5409 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.70697 | 78.574 | 77.086 | +7.40% | -0.07% | 1.18x | 22.8 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 2 | CAP/USD | 0.106357 | 77.776 | 80.974 | +10.96% | -0.22% | 0.79x | 3.9 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 49364.4 | 72.465 | 57.572 | +0.37% | -0.02% | 4.93x | 0.0 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.81327 | 70.657 | 57.137 | +0.35% | -0.18% | 2.44x | 0.6 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XMR/USD | 398.86 | 70.127 | 78.776 | +3.83% | -0.23% | 0.25x | 6.0 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1574.74 | 70.074 | 61.397 | +0.92% | -0.08% | 1.91x | 0.1 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03778 | 65.183 | 65.221 | +4.05% | +0.29% | 0.85x | 2.6 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 8 | CC/USD | 0.08609 | 64.571 | 68.721 | +4.35% | +0.33% | 0.42x | 1.2 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BAT/USD | 0.0701 | 62.214 | 67.562 | +11.93% | +0.79% | 0.07x | 22.9 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.468 | 45.206 | 43.325 | +1.56% | +0.10% | 1.14x | 6.1 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 11 | TAO/USD | 169.3698 | 38.281 | 42.460 | +0.45% | +0.11% | 0.53x | 4.6 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | RIVER/USD | 1.286 | 21.086 | 30.002 | +0.47% | -0.19% | 0.20x | 10.1 | 2026-12-25T20:41:00.501232+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 80.974 | 0.106357 | -0.22% | 0.79x |
| 2 | XMR/USD | 78.776 | 398.86 | -0.23% | 0.25x |
| 3 | DGAI/USD | 77.086 | 0.70697 | -0.07% | 1.18x |
| 4 | CC/USD | 68.721 | 0.08609 | +0.33% | 0.42x |
| 5 | BAT/USD | 67.562 | 0.0701 | +0.79% | 0.07x |
| 6 | NIGHT/USD | 65.221 | 0.03778 | +0.29% | 0.85x |
| 7 | ETH/USD | 61.397 | 1574.74 | -0.08% | 1.91x |
| 8 | XBT/USD | 57.572 | 49364.4 | -0.02% | 4.93x |
| 9 | XRP/USD | 57.137 | 0.81327 | -0.18% | 2.44x |
| 10 | PEARL/USD | 43.325 | 1.468 | +0.10% | 1.14x |
| 11 | TAO/USD | 42.460 | 169.3698 | +0.11% | 0.53x |
| 12 | RIVER/USD | 30.002 | 1.286 | -0.19% | 0.20x |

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

- Persisted scans: 5409; predictions: 52582; observations: 3266437.
- Matured sampled outcomes across 1/6/24/48h: 156907; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51844312658 · **Generation:** 5409 · **Legacy run:** 51844312658
**Main quote time:** 2026-12-25T20:41:06.617087+00:00 · **Legacy report time:** 2026-12-25T20:41:28.857905+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.70697 | 78.57 | -0.07% | 1.18x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 2 | CAP/USD | 0.106357 | 77.78 | -0.22% | 0.79x | WEAK 44/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 49364.4 | 72.47 | -0.02% | 4.93x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.81327 | 70.66 | -0.18% | 2.44x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | XMR/USD | 398.86 | 70.13 | -0.23% | 0.25x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1574.74 | 70.07 | -0.08% | 1.91x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.03778 | 65.18 | +0.29% | 0.85x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 8 | CC/USD | 0.08609 | 64.57 | +0.33% | 0.42x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 9 | BAT/USD | 0.0701 | 62.21 | +0.79% | 0.07x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 10 | PEARL/USD | 1.468 | 45.21 | +0.10% | 1.14x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 11 | TAO/USD | 169.3698 | 38.28 | +0.11% | 0.53x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 12 | RIVER/USD | 1.286 | 21.09 | -0.19% | 0.20x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.12462 | 82.53 | +0.71% | 6.29x | 2860 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
