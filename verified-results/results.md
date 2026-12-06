# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T06:46:53.508690+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47619422761
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2c30c1c19c9daa76095820fc1f46c3500d7d3e58 (atomic ledger/results publication)
**Ledger generation:** 3209 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1389.98 | 101.509 | 87.695 | +4.68% | -0.24% | 2.74x | 0.1 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 58.59 | 93.120 | 79.398 | +3.61% | -0.26% | 3.80x | 1.7 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 260.27 | 91.952 | 87.759 | +5.15% | +0.56% | 1.14x | 6.5 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 4 | BNB/USD | 436.01 | 81.151 | 68.423 | +2.65% | -0.45% | 3.22x | 1.8 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | UNI/USD | 3.7978 | 78.186 | 63.067 | +1.42% | +0.02% | 25.51x | 3.7 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0456325 | 76.326 | 72.624 | +2.57% | -0.05% | 1.40x | 0.7 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.129e-06 | 73.287 | 76.652 | +4.09% | +0.19% | 0.57x | 6.4 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BCH/USD | 164.32 | 71.580 | 69.624 | +4.09% | +0.32% | 1.03x | 7.9 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 9 | STRK/USD | 0.06376 | 68.108 | 48.918 | +0.36% | +3.51% | 1.16x | 17.2 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 10 | TRX/USD | 0.257798 | 64.726 | 58.336 | +1.20% | -0.05% | 1.67x | 1.8 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 43762.4 | 62.604 | 66.939 | +1.71% | -0.44% | 0.79x | 0.0 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5649 | 62.435 | 58.096 | +0.70% | -0.23% | 1.55x | 3.5 | 2026-12-06T06:46:45.232185+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 87.759 | 260.27 | +0.56% | 1.14x |
| 2 | ETH/USD | 87.695 | 1389.98 | -0.24% | 2.74x |
| 3 | SOL/USD | 79.398 | 58.59 | -0.26% | 3.80x |
| 4 | PEPE/USD | 76.652 | 3.129e-06 | +0.19% | 0.57x |
| 5 | XDG/USD | 72.624 | 0.0456325 | -0.05% | 1.40x |
| 6 | BCH/USD | 69.624 | 164.32 | +0.32% | 1.03x |
| 7 | BNB/USD | 68.423 | 436.01 | -0.45% | 3.22x |
| 8 | XBT/USD | 66.939 | 43762.4 | -0.44% | 0.79x |
| 9 | UNI/USD | 63.067 | 3.7978 | +0.02% | 25.51x |
| 10 | TRX/USD | 58.336 | 0.257798 | -0.05% | 1.67x |
| 11 | SUI/USD | 58.096 | 0.5649 | -0.23% | 1.55x |
| 12 | STRK/USD | 48.918 | 0.06376 | +3.51% | 1.16x |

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

- Persisted scans: 3209; predictions: 29469; observations: 1946209.
- Matured sampled outcomes across 1/6/24/48h: 82552; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 493 (sampled only; not a success-rate estimate).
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

**Writer:** 47619422761 · **Generation:** 3209 · **Legacy run:** 47619422761
**Main quote time:** 2026-12-06T06:46:53.508690+00:00 · **Legacy report time:** 2026-12-06T06:47:29.945331+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1389.98 | 101.51 | -0.24% | 2.74x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 58.59 | 93.12 | -0.26% | 3.80x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD ⭐ | 260.27 | 91.95 | +0.56% | 1.14x | STRONG 91/100 | HIGH 62/100 | Watch |
| 4 | BNB/USD | 436.01 | 81.15 | -0.45% | 3.22x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | UNI/USD | 3.7978 | 78.19 | +0.02% | 25.51x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0456325 | 76.33 | -0.05% | 1.40x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.129e-06 | 73.29 | +0.19% | 0.57x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | BCH/USD ⭐ | 164.32 | 71.58 | +0.32% | 1.03x | STRONG 81/100 | HIGH 62/100 | Watch |
| 9 | STRK/USD | 0.06376 | 68.11 | +3.51% | 1.16x | MODERATE 64/100 | VERY_HIGH 78/100 | Watch |
| 10 | TRX/USD | 0.257798 | 64.73 | -0.05% | 1.67x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 43762.4 | 62.60 | -0.44% | 0.79x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.5649 | 62.44 | -0.23% | 1.55x | MODERATE 51/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 260.27 | 87.24 | +0.56% | 1.14x | 14363 | STRONG 84/100 | HIGH 68/100 | Watch |
| 2 | BCH/USD ⭐ | 164.38 | 80.06 | +0.32% | 1.03x | 8143 | STRONG 85/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
