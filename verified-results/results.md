# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T14:08:51.972185+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49558304629
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b133f1ac034fae953017e1eb436e273473013d9b (atomic ledger/results publication)
**Ledger generation:** 4253 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09722 | 103.353 | 96.395 | +6.84% | -1.17% | 2.28x | 7.2 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 2 | CC/USD | 0.07469 | 95.391 | 82.638 | +6.78% | +0.28% | 2.13x | 1.3 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03594 | 79.126 | 76.693 | +4.45% | +0.81% | 0.84x | 8.3 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ADA/USD | 0.122063 | 78.281 | 70.962 | +3.71% | +0.00% | 1.73x | 4.9 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | QNT/USD | 115.83 | 75.410 | 70.287 | +4.17% | +0.72% | 1.15x | 12.1 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 6 | CAP/USD | 0.134067 | 73.062 | 69.249 | +4.39% | +1.31% | 0.73x | 0.1 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TAO/USD | 148.2044 | 66.227 | 70.912 | +2.68% | +0.36% | 0.35x | 5.7 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5519 | 66.222 | 48.219 | +1.98% | +0.60% | 3.35x | 1.8 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 9 | XRP/USD | 0.75374 | 63.003 | 62.785 | +1.12% | -0.09% | 1.07x | 0.1 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.5349 | 61.652 | 68.968 | +5.54% | -0.82% | 0.68x | 11.7 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | INJ/USD | 4.801 | 59.937 | 66.217 | +3.85% | +0.29% | 0.23x | 6.2 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1395.74 | 56.228 | 61.127 | +0.88% | -0.26% | 0.64x | 0.1 | 2026-12-15T14:08:43.797073+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.395 | 0.09722 | -1.17% | 2.28x |
| 2 | CC/USD | 82.638 | 0.07469 | +0.28% | 2.13x |
| 3 | NIGHT/USD | 76.693 | 0.03594 | +0.81% | 0.84x |
| 4 | ADA/USD | 70.962 | 0.122063 | +0.00% | 1.73x |
| 5 | TAO/USD | 70.912 | 148.2044 | +0.36% | 0.35x |
| 6 | QNT/USD | 70.287 | 115.83 | +0.72% | 1.15x |
| 7 | CAP/USD | 69.249 | 0.134067 | +1.31% | 0.73x |
| 8 | PEARL/USD | 68.968 | 1.5349 | -0.82% | 0.68x |
| 9 | INJ/USD | 66.217 | 4.801 | +0.29% | 0.23x |
| 10 | XRP/USD | 62.785 | 0.75374 | -0.09% | 1.07x |
| 11 | ETH/USD | 61.127 | 1395.74 | -0.26% | 0.64x |
| 12 | DOT/USD | 48.219 | 0.5519 | +0.60% | 3.35x |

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

- Persisted scans: 4253; predictions: 40948; observations: 2572319.
- Matured sampled outcomes across 1/6/24/48h: 121721; gap abstentions: 37506. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49558304629 · **Generation:** 4253 · **Legacy run:** 49558304629
**Main quote time:** 2026-12-15T14:08:51.972185+00:00 · **Legacy report time:** 2026-12-15T14:09:16.647176+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09722 | 103.35 | -1.17% | 2.28x | STRONG 80/100 | HIGH 65/100 | Watch |
| 2 | CC/USD ⭐ | 0.07469 | 95.39 | +0.28% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.03594 | 79.13 | +0.81% | 0.84x | STRONG 70/100 | HIGH 62/100 | Watch |
| 4 | ADA/USD | 0.122063 | 78.28 | +0.00% | 1.73x | STRONG 74/100 | HIGH 55/100 | Watch |
| 5 | QNT/USD ⭐ | 115.83 | 75.41 | +0.72% | 1.15x | STRONG 78/100 | HIGH 68/100 | Watch |
| 6 | CAP/USD | 0.134067 | 73.06 | +1.31% | 0.73x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 7 | TAO/USD | 148.2044 | 66.23 | +0.36% | 0.35x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | DOT/USD | 0.5519 | 66.22 | +0.60% | 3.35x | STRONG 88/100 | HIGH 60/100 | Watch |
| 9 | XRP/USD | 0.75374 | 63.00 | -0.09% | 1.07x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | PEARL/USD | 1.5349 | 61.65 | -0.82% | 0.68x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 11 | INJ/USD | 4.801 | 59.94 | +0.29% | 0.23x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1395.74 | 56.23 | -0.26% | 0.64x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 116.05 | 87.75 | +0.72% | 1.15x | 7322 | STRONG 89/100 | HIGH 62/100 | Watch |
| 2 | CC/USD ⭐ | 0.07472 | 80.37 | +0.28% | 2.13x | 6424 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD, QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
