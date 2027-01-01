# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T00:11:16.383832+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53059483082
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 313cd9ebd9c3d56c8bf44cacb1cedea421511006 (atomic ledger/results publication)
**Ledger generation:** 6099 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5051 | 72.168 | 56.188 | +0.31% | +0.20% | 2.94x | 2.0 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SOL/USD | 59.88 | 72.094 | 55.923 | +0.25% | +0.23% | 10.56x | 1.7 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 396.8 | 64.741 | 47.170 | +0.30% | +0.51% | 2.54x | 5.8 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 34.925 | 61.912 | 54.754 | +0.54% | +0.56% | 1.43x | 8.0 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5519 | 61.735 | 56.757 | +0.51% | +0.75% | 1.12x | 3.6 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 6 | STRK/USD | 0.0778 | 60.711 | 55.204 | +0.86% | +0.84% | 1.13x | 11.6 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ZEC/USD | 1016.83 | 57.932 | 56.738 | +0.56% | +0.80% | 0.72x | 4.4 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.42472 | 51.037 | 56.330 | +0.32% | +0.38% | 0.28x | 1.9 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.727e-06 | 47.467 | 43.053 | +0.32% | +0.35% | 1.27x | 5.4 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.52 | 44.365 | 40.312 | +0.27% | +0.31% | 1.25x | 3.6 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SEI/USD | 0.02967 | 29.962 | 29.445 | +0.41% | +0.44% | 0.83x | 10.1 | 2027-01-01T00:11:10.400993+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 56.757 | 0.5519 | +0.75% | 1.12x |
| 2 | ZEC/USD | 56.738 | 1016.83 | +0.80% | 0.72x |
| 3 | LINK/USD | 56.330 | 7.42472 | +0.38% | 0.28x |
| 4 | NEAR/USD | 56.188 | 2.5051 | +0.20% | 2.94x |
| 5 | SOL/USD | 55.923 | 59.88 | +0.23% | 10.56x |
| 6 | STRK/USD | 55.204 | 0.0778 | +0.84% | 1.13x |
| 7 | VVV/USD | 54.754 | 34.925 | +0.56% | 1.43x |
| 8 | XMR/USD | 47.170 | 396.8 | +0.51% | 2.54x |
| 9 | PEPE/USD | 43.053 | 3.727e-06 | +0.35% | 1.27x |
| 10 | AVAX/USD | 40.312 | 5.52 | +0.31% | 1.25x |
| 11 | SEI/USD | 29.445 | 0.02967 | +0.44% | 0.83x |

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

- Persisted scans: 6099; predictions: 59133; observations: 3683443.
- Matured sampled outcomes across 1/6/24/48h: 182899; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1339 (sampled only; not a success-rate estimate).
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

**Writer:** 53059483082 · **Generation:** 6099 · **Legacy run:** 53059483082
**Main quote time:** 2027-01-01T00:11:16.383832+00:00 · **Legacy report time:** 2027-01-01T00:11:53.845305+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5051 | 72.17 | +0.20% | 2.94x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 59.88 | 72.09 | +0.23% | 10.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 396.8 | 64.74 | +0.51% | 2.54x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 34.925 | 61.91 | +0.56% | 1.43x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5519 | 61.73 | +0.75% | 1.12x | STRONG 76/100 | HIGH 62/100 | Watch |
| 6 | STRK/USD ⭐ | 0.0778 | 60.71 | +0.84% | 1.13x | STRONG 70/100 | HIGH 68/100 | Watch |
| 7 | ZEC/USD | 1016.83 | 57.93 | +0.80% | 0.72x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 7.42472 | 51.04 | +0.38% | 0.28x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 3.727e-06 | 47.47 | +0.35% | 1.27x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 10 | AVAX/USD ⭐ | 5.52 | 44.37 | +0.31% | 1.25x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 11 | SEI/USD | 0.02967 | 29.96 | +0.44% | 0.83x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.73991 | 62.20 | +0.21% | 4.63x | 27973 | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 59.89 | 60.58 | +0.23% | 10.56x | 37612 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5519 | 57.24 | +0.75% | 1.12x | 7953 | STRONG 74/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.5062 | 55.83 | +0.20% | 2.94x | 22637 | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD ⭐ | 396.8 | 54.04 | +0.51% | 2.54x | 6762 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 6 | STRK/USD ⭐ | 0.0778 | 50.31 | +0.84% | 1.13x | 17040 | MODERATE 65/100 | HIGH 68/100 | Watch |
| 7 | VVV/USD ⭐ | 34.887 | 45.57 | +0.56% | 1.43x | 10798 | STRONG 73/100 | HIGH 61/100 | Watch |
| 8 | AVAX/USD ⭐ | 5.52 | 44.71 | +0.31% | 1.25x | 4009 | MODERATE 67/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, SOL/USD, XMR/USD, VVV/USD, SUI/USD, STRK/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
