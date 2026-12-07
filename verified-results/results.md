# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T09:13:20.167244+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47787122934
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1e0a15bd537ac121b644c744b5361c7724ceeefc (atomic ledger/results publication)
**Ledger generation:** 3369 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.794e-06 | 98.800 | 94.724 | +8.12% | +0.21% | 1.30x | 10.6 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 314.77 | 94.004 | 82.694 | +5.55% | +0.74% | 1.76x | 22.3 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1510.39 | 89.651 | 93.096 | +5.57% | +0.28% | 0.51x | 1.8 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XDG/USD | 0.050557 | 89.471 | 75.379 | +3.18% | -0.18% | 4.52x | 3.8 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 48526.4 | 85.378 | 85.480 | +4.61% | +0.18% | 0.90x | 3.6 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.80584 | 84.691 | 87.103 | +4.76% | -0.43% | 0.97x | 2.5 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LINK/USD | 7.73031 | 73.610 | 70.127 | +2.46% | +0.13% | 1.28x | 4.1 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 8 | VVV/USD | 24.593 | 72.165 | 78.951 | +4.80% | -0.12% | 0.38x | 7.3 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04671 | 71.924 | 64.286 | +2.93% | +0.06% | 1.73x | 2.1 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TAO/USD | 159.8323 | 69.920 | 71.287 | +3.01% | +0.02% | 0.85x | 9.5 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SOL/USD | 62.59 | 67.965 | 70.685 | +2.35% | -0.37% | 0.91x | 1.6 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.602 | 66.878 | 70.885 | +2.63% | +0.03% | 0.58x | 5.0 | 2026-12-07T09:13:11.812294+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 94.724 | 3.794e-06 | +0.21% | 1.30x |
| 2 | ETH/USD | 93.096 | 1510.39 | +0.28% | 0.51x |
| 3 | XRP/USD | 87.103 | 0.80584 | -0.43% | 0.97x |
| 4 | XBT/USD | 85.480 | 48526.4 | +0.18% | 0.90x |
| 5 | XMR/USD | 82.694 | 314.77 | +0.74% | 1.76x |
| 6 | VVV/USD | 78.951 | 24.593 | -0.12% | 0.38x |
| 7 | XDG/USD | 75.379 | 0.050557 | -0.18% | 4.52x |
| 8 | TAO/USD | 71.287 | 159.8323 | +0.02% | 0.85x |
| 9 | SUI/USD | 70.885 | 0.602 | +0.03% | 0.58x |
| 10 | SOL/USD | 70.685 | 62.59 | -0.37% | 0.91x |
| 11 | LINK/USD | 70.127 | 7.73031 | +0.13% | 1.28x |
| 12 | NIGHT/USD | 64.286 | 0.04671 | +0.06% | 1.73x |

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

- Persisted scans: 3369; predictions: 31352; observations: 2043416.
- Matured sampled outcomes across 1/6/24/48h: 88841; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47787122934 · **Generation:** 3369 · **Legacy run:** 47787122934
**Main quote time:** 2026-12-07T09:13:20.167244+00:00 · **Legacy report time:** 2026-12-07T09:13:51.657872+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.794e-06 | 98.80 | +0.21% | 1.30x | STRONG 99/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD ⭐ | 314.77 | 94.00 | +0.74% | 1.76x | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 3 | ETH/USD | 1510.39 | 89.65 | +0.28% | 0.51x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 4 | XDG/USD | 0.050557 | 89.47 | -0.18% | 4.52x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 48526.4 | 85.38 | +0.18% | 0.90x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD | 0.80584 | 84.69 | -0.43% | 0.97x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 7 | LINK/USD | 7.73031 | 73.61 | +0.13% | 1.28x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 8 | VVV/USD | 24.593 | 72.16 | -0.12% | 0.38x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 9 | NIGHT/USD ⭐ | 0.04671 | 71.92 | +0.06% | 1.73x | STRONG 81/100 | HIGH 55/100 | Watch |
| 10 | TAO/USD | 159.8323 | 69.92 | +0.02% | 0.85x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | SOL/USD | 62.59 | 67.96 | -0.37% | 0.91x | WEAK 39/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.602 | 66.88 | +0.03% | 0.58x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.8e-06 | 96.58 | +0.21% | 1.30x | 11475 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 314.95 | 90.26 | +0.74% | 1.76x | 13275 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.04671 | 79.91 | +0.06% | 1.73x | 19745 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, XMR/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
