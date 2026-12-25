# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T04:33:02.508037+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51723488802
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 78a75af529bcbee0526affc0082c53e3bd4e873b (atomic ledger/results publication)
**Ledger generation:** 5343 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03749 | 83.237 | 69.967 | +3.25% | -0.35% | 2.50x | 2.7 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.5268 | 73.358 | 72.264 | +6.06% | -0.93% | 1.57x | 5.7 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 3 | SOL/USD | 61.55 | 73.061 | 58.306 | +0.59% | -0.05% | 3.72x | 1.6 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1566.44 | 72.002 | 57.673 | +0.39% | -0.13% | 8.19x | 0.1 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1334 | 68.840 | 61.407 | +1.99% | +0.38% | 1.56x | 15.0 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2604 | 68.388 | 57.683 | +0.70% | +0.17% | 1.99x | 4.4 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 49344 | 61.159 | 57.281 | +0.33% | -0.05% | 1.41x | 0.0 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5848 | 56.017 | 55.945 | +0.26% | +0.12% | 0.95x | 1.7 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 9 | BAT/USD | 0.06654 | 55.400 | 65.546 | +6.24% | -0.76% | 0.37x | 21.0 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | ZEC/USD | 815.31 | 54.466 | 59.221 | +0.88% | +0.09% | 0.48x | 3.9 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5605 | 52.854 | 36.244 | +0.27% | +0.32% | 4.10x | 1.8 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 12 | CAP/USD | 0.096263 | 51.449 | 37.128 | +0.43% | -0.14% | 3.46x | 1.9 | 2026-12-25T04:32:56.383951+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ANTS/USD | 72.264 | 0.5268 | -0.93% | 1.57x |
| 2 | NIGHT/USD | 69.967 | 0.03749 | -0.35% | 2.50x |
| 3 | BAT/USD | 65.546 | 0.06654 | -0.76% | 0.37x |
| 4 | ENA/USD | 61.407 | 0.1334 | +0.38% | 1.56x |
| 5 | ZEC/USD | 59.221 | 815.31 | +0.09% | 0.48x |
| 6 | SOL/USD | 58.306 | 61.55 | -0.05% | 3.72x |
| 7 | NEAR/USD | 57.683 | 2.2604 | +0.17% | 1.99x |
| 8 | ETH/USD | 57.673 | 1566.44 | -0.13% | 8.19x |
| 9 | XBT/USD | 57.281 | 49344 | -0.05% | 1.41x |
| 10 | SUI/USD | 55.945 | 0.5848 | +0.12% | 0.95x |
| 11 | CAP/USD | 37.128 | 0.096263 | -0.14% | 3.46x |
| 12 | DOT/USD | 36.244 | 0.5605 | +0.32% | 4.10x |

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

- Persisted scans: 5343; predictions: 51821; observations: 3226639.
- Matured sampled outcomes across 1/6/24/48h: 154030; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51723488802 · **Generation:** 5343 · **Legacy run:** 51723488802
**Main quote time:** 2026-12-25T04:33:02.508037+00:00 · **Legacy report time:** 2026-12-25T04:33:31.048334+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03749 | 83.24 | -0.35% | 2.50x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | ANTS/USD | 0.5268 | 73.36 | -0.93% | 1.57x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 3 | SOL/USD | 61.55 | 73.06 | -0.05% | 3.72x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1566.44 | 72.00 | -0.13% | 8.19x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1334 | 68.84 | +0.38% | 1.56x | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 6 | NEAR/USD ⭐ | 2.2604 | 68.39 | +0.17% | 1.99x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 49344 | 61.16 | -0.05% | 1.41x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.5848 | 56.02 | +0.12% | 0.95x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 9 | BAT/USD | 0.06654 | 55.40 | -0.76% | 0.37x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 10 | ZEC/USD | 815.31 | 54.47 | +0.09% | 0.48x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.5605 | 52.85 | +0.32% | 4.10x | STRONG 81/100 | HIGH 60/100 | Watch |
| 12 | CAP/USD | 0.096263 | 51.45 | -0.14% | 3.46x | MODERATE 56/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1334 | 64.20 | +0.38% | 1.56x | 7257 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2608 | 57.09 | +0.17% | 1.99x | 10598 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
