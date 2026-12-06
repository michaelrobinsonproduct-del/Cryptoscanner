# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T08:46:56.433272+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47629437873
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8f572790e03ba659ea95822de58d3b361cb65ecd (atomic ledger/results publication)
**Ledger generation:** 3221 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.069 | 92.463 | 77.322 | +3.89% | +0.34% | 2.35x | 9.9 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | BCH/USD | 167.67 | 87.597 | 85.979 | +6.21% | +0.78% | 0.77x | 7.8 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1396.85 | 84.857 | 91.317 | +5.19% | +0.16% | 0.27x | 0.1 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04406 | 80.942 | 65.601 | +2.13% | +0.07% | 2.79x | 2.3 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 60.28 | 79.241 | 71.815 | +2.64% | +0.15% | 1.67x | 3.3 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 59 | 78.477 | 84.480 | +4.33% | -0.12% | 0.46x | 1.7 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0459788 | 75.862 | 78.390 | +3.34% | +0.29% | 0.60x | 0.0 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 3.8647 | 75.821 | 75.989 | +3.20% | +0.34% | 0.81x | 2.8 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.129e-06 | 71.350 | 73.693 | +4.09% | +0.64% | 0.44x | 12.8 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TAO/USD | 148.573 | 69.751 | 74.648 | +3.08% | +0.34% | 0.34x | 3.9 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 438.67 | 68.203 | 72.434 | +3.28% | +0.15% | 0.50x | 1.6 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 43935.6 | 62.670 | 69.757 | +2.11% | +0.08% | 0.25x | 0.0 | 2026-12-06T08:46:47.514975+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 91.317 | 1396.85 | +0.16% | 0.27x |
| 2 | BCH/USD | 85.979 | 167.67 | +0.78% | 0.77x |
| 3 | SOL/USD | 84.480 | 59 | -0.12% | 0.46x |
| 4 | XDG/USD | 78.390 | 0.0459788 | +0.29% | 0.60x |
| 5 | INJ/USD | 77.322 | 5.069 | +0.34% | 2.35x |
| 6 | UNI/USD | 75.989 | 3.8647 | +0.34% | 0.81x |
| 7 | TAO/USD | 74.648 | 148.573 | +0.34% | 0.34x |
| 8 | PEPE/USD | 73.693 | 3.129e-06 | +0.64% | 0.44x |
| 9 | BNB/USD | 72.434 | 438.67 | +0.15% | 0.50x |
| 10 | HYPE/USD | 71.815 | 60.28 | +0.15% | 1.67x |
| 11 | XBT/USD | 69.757 | 43935.6 | +0.08% | 0.25x |
| 12 | NIGHT/USD | 65.601 | 0.04406 | +0.07% | 2.79x |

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

- Persisted scans: 3221; predictions: 29613; observations: 1953493.
- Matured sampled outcomes across 1/6/24/48h: 82970; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 505 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47629437873 · **Generation:** 3221 · **Legacy run:** 47629437873
**Main quote time:** 2026-12-06T08:46:56.433272+00:00 · **Legacy report time:** 2026-12-06T08:47:31.742156+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.069 | 92.46 | +0.34% | 2.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BCH/USD | 167.67 | 87.60 | +0.78% | 0.77x | STRONG 74/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1396.85 | 84.86 | +0.16% | 0.27x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.04406 | 80.94 | +0.07% | 2.79x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 60.28 | 79.24 | +0.15% | 1.67x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 59 | 78.48 | -0.12% | 0.46x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 7 | XDG/USD | 0.0459788 | 75.86 | +0.29% | 0.60x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD | 3.8647 | 75.82 | +0.34% | 0.81x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 9 | PEPE/USD | 3.129e-06 | 71.35 | +0.64% | 0.44x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 10 | TAO/USD | 148.573 | 69.75 | +0.34% | 0.34x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 438.67 | 68.20 | +0.15% | 0.50x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 43935.6 | 62.67 | +0.08% | 0.25x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.072 | 100.00 | +0.34% | 2.35x | 22803 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD | 280.88 | 100.00 | +4.32% | 4.58x | 14609 | STRONG 95/100 | VERY_HIGH 77/100 | Watch |
| 3 | HYPE/USD ⭐ | 60.33 | 81.18 | +0.15% | 1.67x | 48834 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** INJ/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
