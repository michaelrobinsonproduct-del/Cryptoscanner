# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T16:59:06.706738+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46286616184
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 1463904172622108fbf72a9f598d5c82ed8e2220 (atomic ledger/results publication)
**Ledger generation:** 2328 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05505 | 99.864 | 85.862 | +4.54% | -0.20% | 3.82x | 1.8 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.496e-06 | 83.833 | 69.546 | +3.55% | -0.14% | 4.40x | 2.9 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0580096 | 80.475 | 64.484 | +2.30% | +0.20% | 2.72x | 0.7 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 72.11 | 79.885 | 70.496 | +2.31% | +0.01% | 1.93x | 1.4 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 65.43 | 76.414 | 83.716 | +4.32% | +0.03% | 0.25x | 3.1 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZEC/USD | 742.2 | 72.939 | 77.288 | +3.19% | +0.48% | 0.32x | 0.1 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 60042.3 | 65.235 | 63.477 | +1.21% | +0.09% | 1.13x | 0.0 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | OP/USD | 0.0716 | 62.666 | 62.552 | +4.99% | +0.70% | 0.66x | 13.9 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | KNTQ/USD | 0.21325 | 62.542 | 61.972 | +4.47% | +1.15% | 0.48x | 0.9 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | ETH/USD | 1663.13 | 58.126 | 62.229 | +1.04% | +0.10% | 0.54x | 0.1 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.94661 | 57.328 | 60.432 | +0.78% | +0.09% | 0.64x | 0.1 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6642 | 47.615 | 53.725 | +1.39% | -0.02% | 0.40x | 1.5 | 2026-11-29T16:58:58.188959+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 85.862 | 0.05505 | -0.20% | 3.82x |
| 2 | HYPE/USD | 83.716 | 65.43 | +0.03% | 0.25x |
| 3 | ZEC/USD | 77.288 | 742.2 | +0.48% | 0.32x |
| 4 | SOL/USD | 70.496 | 72.11 | +0.01% | 1.93x |
| 5 | PEPE/USD | 69.546 | 3.496e-06 | -0.14% | 4.40x |
| 6 | XDG/USD | 64.484 | 0.0580096 | +0.20% | 2.72x |
| 7 | XBT/USD | 63.477 | 60042.3 | +0.09% | 1.13x |
| 8 | OP/USD | 62.552 | 0.0716 | +0.70% | 0.66x |
| 9 | ETH/USD | 62.229 | 1663.13 | +0.10% | 0.54x |
| 10 | KNTQ/USD | 61.972 | 0.21325 | +1.15% | 0.48x |
| 11 | XRP/USD | 60.432 | 0.94661 | +0.09% | 0.64x |
| 12 | SUI/USD | 53.725 | 0.6642 | -0.02% | 0.40x |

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

- Persisted scans: 2328; predictions: 20349; observations: 1410166.
- Matured sampled outcomes across 1/6/24/48h: 51605; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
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

**Writer:** 46286616184 · **Generation:** 2328 · **Legacy run:** 46286616184
**Main quote time:** 2026-11-29T16:59:06.706738+00:00 · **Legacy report time:** 2026-11-29T17:00:08.934852+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05505 | 99.86 | -0.20% | 3.82x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 3.496e-06 | 83.83 | -0.14% | 4.40x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0580096 | 80.47 | +0.20% | 2.72x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD | 72.11 | 79.88 | +0.01% | 1.93x | STRONG 75/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 65.43 | 76.41 | +0.03% | 0.25x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZEC/USD | 742.2 | 72.94 | +0.48% | 0.32x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD | 60042.3 | 65.24 | +0.09% | 1.13x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | OP/USD ⭐ | 0.0716 | 62.67 | +0.70% | 0.66x | MODERATE 66/100 | VERY_HIGH 81/100 | Watch |
| 9 | KNTQ/USD | 0.21325 | 62.54 | +1.15% | 0.48x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 10 | ETH/USD | 1663.13 | 58.13 | +0.10% | 0.54x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.94661 | 57.33 | +0.09% | 0.64x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.6642 | 47.61 | -0.02% | 0.40x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05524 | 95.90 | +0.97% | 3.89x | 21009 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0580172 | 79.53 | +0.19% | 1.96x | 6587 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | OP/USD ⭐ | 0.0718 | 77.15 | +0.84% | 1.46x | 3191 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 4 | PUMP/USD | 0.002655 | 74.80 | +0.64% | 1.09x | 2932 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NIGHT/USD, XDG/USD, OP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
