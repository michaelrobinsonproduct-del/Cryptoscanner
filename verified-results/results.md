# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T20:39:51.412481+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47197400895
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9a65bd38f1196f281f467491f0a973a376dde134 (atomic ledger/results publication)
**Ledger generation:** 2906 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3055 | 99.871 | 87.909 | +5.22% | -0.55% | 2.47x | 7.3 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.0504 | 99.348 | 92.005 | +5.70% | -0.28% | 1.87x | 2.0 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PAXG/USD | 3730.12 | 87.691 | 73.844 | +2.78% | -0.23% | 2.98x | 1.2 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | INJ/USD | 6.169 | 79.478 | 68.605 | +2.41% | -0.83% | 7.14x | 6.5 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8 | 67.894 | 60.035 | +3.15% | -1.43% | 4.53x | 6.3 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | SHX/USD | 0.003349 | 65.128 | 60.054 | +4.66% | -0.06% | 1.54x | 9.0 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 7 | TRIA/USD | 0.002584 | 64.837 | 58.426 | +7.40% | -0.92% | 2.10x | 34.9 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | XAUT/USD | 3728.7 | 62.004 | 63.121 | +2.66% | -0.06% | 0.92x | 0.3 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XPL/USD | 0.04593 | 40.297 | 38.037 | +1.06% | -0.33% | 1.39x | 6.5 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.5011 | 37.615 | 53.942 | +2.57% | -2.11% | 0.42x | 24.7 | 2026-12-03T20:39:47.050002+00:00 | Not calibrated | WEAK 14/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.005 | 0.0504 | -0.28% | 1.87x |
| 2 | NEAR/USD | 87.909 | 3.3055 | -0.55% | 2.47x |
| 3 | PAXG/USD | 73.844 | 3730.12 | -0.23% | 2.98x |
| 4 | INJ/USD | 68.605 | 6.169 | -0.83% | 7.14x |
| 5 | XAUT/USD | 63.121 | 3728.7 | -0.06% | 0.92x |
| 6 | SHX/USD | 60.054 | 0.003349 | -0.06% | 1.54x |
| 7 | TRUMP/USD | 60.035 | 0.8 | -1.43% | 4.53x |
| 8 | TRIA/USD | 58.426 | 0.002584 | -0.92% | 2.10x |
| 9 | PEARL/USD | 53.942 | 1.5011 | -2.11% | 0.42x |
| 10 | XPL/USD | 38.037 | 0.04593 | -0.33% | 1.39x |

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

- Persisted scans: 2906; predictions: 26555; observations: 1762715.
- Matured sampled outcomes across 1/6/24/48h: 73334; gap abstentions: 28275. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47197400895 · **Generation:** 2906 · **Legacy run:** 47197400895
**Main quote time:** 2026-12-03T20:39:51.412481+00:00 · **Legacy report time:** 2026-12-03T20:40:51.173328+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3055 | 99.87 | -0.55% | 2.47x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.0504 | 99.35 | -0.28% | 1.87x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | PAXG/USD | 3730.12 | 87.69 | -0.23% | 2.98x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | INJ/USD ⭐ | 6.169 | 79.48 | -0.83% | 7.14x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | TRUMP/USD | 0.8 | 67.89 | -1.43% | 4.53x | MODERATE 64/100 | HIGH 65/100 | Do nothing |
| 6 | SHX/USD | 0.003349 | 65.13 | -0.06% | 1.54x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 7 | TRIA/USD | 0.002584 | 64.84 | -0.92% | 2.10x | MODERATE 52/100 | EXTREME 85/100 | Do nothing |
| 8 | XAUT/USD | 3728.7 | 62.00 | -0.06% | 0.92x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | XPL/USD ⭐ | 0.04593 | 40.30 | -0.33% | 1.39x | MODERATE 50/100 | HIGH 66/100 | Watch |
| 10 | PEARL/USD | 1.5011 | 37.61 | -2.11% | 0.42x | WEAK 14/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 6.171 | 76.63 | +0.11% | 7.14x | 15143 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | XPL/USD ⭐ | 0.04593 | 51.06 | +0.70% | 1.32x | 6155 | STRONG 81/100 | HIGH 60/100 | Watch |

**Same-run overlap:** INJ/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
