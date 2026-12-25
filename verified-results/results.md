# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T00:12:48.458508+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51690324553
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 83b1d702cebe0d9e1bf088ec704f92409a988f91 (atomic ledger/results publication)
**Ledger generation:** 5325 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003202 | 63.669 | 47.413 | +0.57% | +0.25% | 6.12x | 6.2 | 2026-12-25T00:12:42.560017+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04392 | 48.572 | 32.200 | +0.25% | +0.27% | 5.31x | 4.6 | 2026-12-25T00:12:42.560017+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.66554 | 45.322 | 41.955 | +1.11% | +0.87% | 0.90x | 15.9 | 2026-12-25T00:12:42.560017+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 4 | FIGHT/USD | 0.02194 | 33.696 | 22.570 | +0.46% | -0.77% | 4.32x | 27.4 | 2026-12-25T00:12:42.560017+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | ZBCN/USD | 0.001435 | 32.161 | 29.349 | +1.77% | +0.49% | 1.03x | 27.9 | 2026-12-25T00:12:42.560017+00:00 | Not calibrated | WEAK 41/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | LIGHTER/USD | 2.59 | 30.723 | 33.943 | +0.27% | +0.35% | 0.50x | 7.7 | 2026-12-25T00:12:42.560017+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 47.413 | 0.003202 | +0.25% | 6.12x |
| 2 | DGAI/USD | 41.955 | 0.66554 | +0.87% | 0.90x |
| 3 | LIGHTER/USD | 33.943 | 2.59 | +0.35% | 0.50x |
| 4 | SKY/USD | 32.200 | 0.04392 | +0.27% | 5.31x |
| 5 | ZBCN/USD | 29.349 | 0.001435 | +0.49% | 1.03x |
| 6 | FIGHT/USD | 22.570 | 0.02194 | -0.77% | 4.32x |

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

- Persisted scans: 5325; predictions: 51629; observations: 3215786.
- Matured sampled outcomes across 1/6/24/48h: 153349; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51690324553 · **Generation:** 5325 · **Legacy run:** 51690324553
**Main quote time:** 2026-12-25T00:12:48.458508+00:00 · **Legacy report time:** 2026-12-25T00:13:11.506198+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003202 | 63.67 | +0.25% | 6.12x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04392 | 48.57 | +0.27% | 5.31x | STRONG 89/100 | HIGH 60/100 | Consider small entry |
| 3 | DGAI/USD | 0.66554 | 45.32 | +0.87% | 0.90x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 4 | FIGHT/USD | 0.02194 | 33.70 | -0.77% | 4.32x | WEAK 37/100 | VERY_HIGH 78/100 | Watch |
| 5 | ZBCN/USD ⭐ | 0.001435 | 32.16 | +0.49% | 1.03x | MODERATE 51/100 | EXTREME 86/100 | Do nothing |
| 6 | LIGHTER/USD | 2.59 | 30.72 | +0.35% | 0.50x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003204 | 50.76 | +0.25% | 6.12x | 7394 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 2 | ZBCN/USD ⭐ | 0.001433 | 41.14 | +0.49% | 1.03x | 2328 | MODERATE 56/100 | EXTREME 86/100 | Do nothing |
| 3 | SKY/USD ⭐ | 0.04392 | 36.79 | +0.27% | 5.31x | 4133 | STRONG 83/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, SKY/USD, ZBCN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
