# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T07:17:38.529764+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50458215290
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9ad593e40311599e98a826ff7d566663b8de5841 (atomic ledger/results publication)
**Ledger generation:** 4659 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 175.6295 | 117.138 | 97.841 | +6.94% | +0.86% | 5.73x | 4.3 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03948 | 108.955 | 95.939 | +10.03% | -0.30% | 2.45x | 2.5 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 4.171e-06 | 99.498 | 87.243 | +5.35% | -0.55% | 6.01x | 4.8 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6159 | 94.270 | 84.174 | +4.28% | +0.57% | 1.72x | 1.6 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 60.22 | 90.467 | 84.037 | +4.39% | +0.25% | 1.52x | 3.3 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1566.69 | 89.812 | 79.042 | +3.44% | +0.09% | 2.03x | 0.1 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XDG/USD | 0.05014 | 77.580 | 79.010 | +4.70% | +0.13% | 0.79x | 1.2 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.4473 | 77.073 | 80.496 | +3.96% | +0.48% | 0.42x | 4.5 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79614 | 73.277 | 78.088 | +3.39% | +0.15% | 0.44x | 1.3 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 685.66 | 71.936 | 64.003 | +1.60% | +0.34% | 1.62x | 4.4 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XBT/USD | 47091.4 | 70.551 | 76.300 | +3.04% | +0.11% | 0.37x | 0.0 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 8.01389 | 70.067 | 69.176 | +2.29% | +0.37% | 0.90x | 3.7 | 2026-12-19T07:17:29.978907+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.841 | 175.6295 | +0.86% | 5.73x |
| 2 | NIGHT/USD | 95.939 | 0.03948 | -0.30% | 2.45x |
| 3 | PEPE/USD | 87.243 | 4.171e-06 | -0.55% | 6.01x |
| 4 | SUI/USD | 84.174 | 0.6159 | +0.57% | 1.72x |
| 5 | SOL/USD | 84.037 | 60.22 | +0.25% | 1.52x |
| 6 | NEAR/USD | 80.496 | 2.4473 | +0.48% | 0.42x |
| 7 | ETH/USD | 79.042 | 1566.69 | +0.09% | 2.03x |
| 8 | XDG/USD | 79.010 | 0.05014 | +0.13% | 0.79x |
| 9 | XRP/USD | 78.088 | 0.79614 | +0.15% | 0.44x |
| 10 | XBT/USD | 76.300 | 47091.4 | +0.11% | 0.37x |
| 11 | LINK/USD | 69.176 | 8.01389 | +0.37% | 0.90x |
| 12 | ZEC/USD | 64.003 | 685.66 | +0.34% | 1.62x |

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

- Persisted scans: 4659; predictions: 45772; observations: 2815457.
- Matured sampled outcomes across 1/6/24/48h: 135514; gap abstentions: 43675. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50458215290 · **Generation:** 4659 · **Legacy run:** 50458215290
**Main quote time:** 2026-12-19T07:17:38.529764+00:00 · **Legacy report time:** 2026-12-19T07:18:17.803192+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 175.6295 | 117.14 | +0.86% | 5.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03948 | 108.96 | -0.30% | 2.45x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD | 4.171e-06 | 99.50 | -0.55% | 6.01x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6159 | 94.27 | +0.57% | 1.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 60.22 | 90.47 | +0.25% | 1.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1566.69 | 89.81 | +0.09% | 2.03x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD | 0.05014 | 77.58 | +0.13% | 0.79x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 2.4473 | 77.07 | +0.48% | 0.42x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.79614 | 73.28 | +0.15% | 0.44x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 685.66 | 71.94 | +0.34% | 1.62x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 11 | XBT/USD | 47091.4 | 70.55 | +0.11% | 0.37x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 8.01389 | 70.07 | +0.37% | 0.90x | MODERATE 65/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 175.83 | 100.00 | +0.86% | 5.73x | 10749 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.19 | 99.50 | +0.25% | 1.52x | 42665 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1567.43 | 98.12 | +0.09% | 2.03x | 58333 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6159 | 98.12 | +0.57% | 1.72x | 6985 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, SUI/USD, SOL/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
