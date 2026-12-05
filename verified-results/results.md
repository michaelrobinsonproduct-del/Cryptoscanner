# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T01:15:32.145715+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47459494617
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0296cff32c819ba8c129ec73dd5e9fd509a6ee43 (atomic ledger/results publication)
**Ledger generation:** 3064 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03446 | 98.072 | 92.737 | +7.39% | +0.91% | 1.08x | 14.5 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | STRONG 79/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PAXG/USD | 3761.9 | 71.416 | 56.314 | +0.34% | +0.02% | 6.12x | 2.1 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.82229 | 46.992 | 39.112 | +2.34% | +1.43% | 1.07x | 42.4 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 4 | XAUT/USD | 3758.5 | 44.941 | 46.901 | +0.30% | +0.10% | 0.75x | 0.3 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.077 | 43.465 | 28.224 | +0.87% | +0.05% | 3.18x | 38.5 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 6 | SKY/USD | 0.0413 | 42.374 | 49.430 | +3.25% | -0.17% | 0.38x | 14.5 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | WEAK 21/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | ZRO/USD | 0.708 | 36.903 | 42.402 | +0.85% | -0.70% | 0.80x | 14.1 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | ASTER/USD | 0.34177 | 35.715 | 33.604 | +0.39% | +1.02% | 0.70x | 13.5 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | BIGTIME/USD | 0.004583 | 25.258 | 41.922 | +3.43% | -2.06% | 0.36x | 28.4 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | WEAK 8/100 | EXTREME 97/100 | Do nothing | WATCH |
| 10 | SHX/USD | 0.003053 | 25.217 | 16.481 | +0.46% | +0.66% | 1.54x | 36.1 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | BILL/USD | 0.003201 | 23.858 | 27.976 | +0.66% | +0.28% | 0.45x | 18.8 | 2026-12-05T01:15:28.749421+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 92.737 | 0.03446 | +0.91% | 1.08x |
| 2 | PAXG/USD | 56.314 | 3761.9 | +0.02% | 6.12x |
| 3 | SKY/USD | 49.430 | 0.0413 | -0.17% | 0.38x |
| 4 | XAUT/USD | 46.901 | 3758.5 | +0.10% | 0.75x |
| 5 | ZRO/USD | 42.402 | 0.708 | -0.70% | 0.80x |
| 6 | BIGTIME/USD | 41.922 | 0.004583 | -2.06% | 0.36x |
| 7 | DGAI/USD | 39.112 | 0.82229 | +1.43% | 1.07x |
| 8 | ASTER/USD | 33.604 | 0.34177 | +1.02% | 0.70x |
| 9 | LIGHTER/USD | 28.224 | 2.077 | +0.05% | 3.18x |
| 10 | BILL/USD | 27.976 | 0.003201 | +0.28% | 0.45x |
| 11 | SHX/USD | 16.481 | 0.003053 | +0.66% | 1.54x |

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

- Persisted scans: 3064; predictions: 27809; observations: 1858257.
- Matured sampled outcomes across 1/6/24/48h: 76979; gap abstentions: 30713. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47459494617 · **Generation:** 3064 · **Legacy run:** 47459494617
**Main quote time:** 2026-12-05T01:15:32.145715+00:00 · **Legacy report time:** 2026-12-05T01:16:04.020518+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03446 | 98.07 | +0.91% | 1.08x | STRONG 89/100 | HIGH 68/100 | Watch |
| 2 | PAXG/USD | 3761.9 | 71.42 | +0.02% | 6.12x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD | 0.82229 | 46.99 | +1.43% | 1.07x | WEAK 43/100 | VERY_HIGH 84/100 | Watch |
| 4 | XAUT/USD | 3758.5 | 44.94 | +0.10% | 0.75x | WEAK 42/100 | HIGH 62/100 | Watch |
| 5 | LIGHTER/USD | 2.077 | 43.47 | +0.05% | 3.18x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 6 | SKY/USD | 0.0413 | 42.37 | -0.17% | 0.38x | WEAK 21/100 | EXTREME 87/100 | Do nothing |
| 7 | ZRO/USD | 0.708 | 36.90 | -0.70% | 0.80x | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | ASTER/USD | 0.34177 | 35.71 | +1.02% | 0.70x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 9 | BIGTIME/USD | 0.004583 | 25.26 | -2.06% | 0.36x | WEAK 8/100 | EXTREME 97/100 | Do nothing |
| 10 | SHX/USD ⭐ | 0.003053 | 25.22 | +0.66% | 1.54x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 11 | BILL/USD | 0.003201 | 23.86 | +0.28% | 0.45x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03445 | 88.05 | +0.91% | 1.08x | 17083 | STRONG 84/100 | HIGH 68/100 | Watch |
| 2 | TRX/USD | 0.265907 | 45.34 | +0.30% | 1.95x | 7772 | MODERATE 68/100 | HIGH 55/100 | Watch |
| 3 | SHX/USD ⭐ | 0.003053 | 30.33 | +0.66% | 1.54x | 2383 | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** STRK/USD, SHX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
