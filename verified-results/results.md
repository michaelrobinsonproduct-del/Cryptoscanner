# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T18:39:30.909714+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47398282119
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d1aa27b279d810c65aa12c06b3788c06e7f6d00e (atomic ledger/results publication)
**Ledger generation:** 3031 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02564 | 86.776 | 80.559 | +6.83% | -0.08% | 1.66x | 11.7 | 2026-12-04T18:39:26.643002+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PAXG/USD | 3732.61 | 54.088 | 53.763 | +0.64% | +0.07% | 1.00x | 1.0 | 2026-12-04T18:39:26.643002+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 3 | WIF/USD | 0.1368 | 53.791 | 33.991 | +1.33% | +0.96% | 2.67x | 14.6 | 2026-12-04T18:39:26.643002+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 4 | XPL/USD | 0.04623 | 51.054 | 37.615 | +1.14% | +0.37% | 2.16x | 6.5 | 2026-12-04T18:39:26.643002+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09484 | 49.118 | 56.734 | +0.93% | -0.48% | 0.48x | 9.5 | 2026-12-04T18:39:26.643002+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ARB/USD | 0.1226 | 49.084 | 48.865 | +2.17% | +0.74% | 0.65x | 16.3 | 2026-12-04T18:39:26.643002+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XAUT/USD | 3737.1 | 44.702 | 48.593 | +0.81% | +0.09% | 0.57x | 0.3 | 2026-12-04T18:39:26.643002+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | MEGA/USD | 0.03799 | 41.144 | 40.047 | +3.15% | +0.66% | 0.78x | 26.4 | 2026-12-04T18:39:26.643002+00:00 | Not calibrated | WEAK 41/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 80.559 | 0.02564 | -0.08% | 1.66x |
| 2 | ALGO/USD | 56.734 | 0.09484 | -0.48% | 0.48x |
| 3 | PAXG/USD | 53.763 | 3732.61 | +0.07% | 1.00x |
| 4 | ARB/USD | 48.865 | 0.1226 | +0.74% | 0.65x |
| 5 | XAUT/USD | 48.593 | 3737.1 | +0.09% | 0.57x |
| 6 | MEGA/USD | 40.047 | 0.03799 | +0.66% | 0.78x |
| 7 | XPL/USD | 37.615 | 0.04623 | +0.37% | 2.16x |
| 8 | WIF/USD | 33.991 | 0.1368 | +0.96% | 2.67x |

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

- Persisted scans: 3031; predictions: 27591; observations: 1838361.
- Matured sampled outcomes across 1/6/24/48h: 76056; gap abstentions: 30318. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47398282119 · **Generation:** 3031 · **Legacy run:** 47398282119
**Main quote time:** 2026-12-04T18:39:30.909714+00:00 · **Legacy report time:** 2026-12-04T18:39:59.247832+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02564 | 86.78 | -0.08% | 1.66x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 2 | PAXG/USD | 3732.61 | 54.09 | +0.07% | 1.00x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 3 | WIF/USD ⭐ | 0.1368 | 53.79 | +0.96% | 2.67x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 4 | XPL/USD ⭐ | 0.04623 | 51.05 | +0.37% | 2.16x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 5 | ALGO/USD | 0.09484 | 49.12 | -0.48% | 0.48x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ARB/USD | 0.1226 | 49.08 | +0.74% | 0.65x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 7 | XAUT/USD | 3737.1 | 44.70 | +0.09% | 0.57x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 8 | MEGA/USD | 0.03799 | 41.14 | +0.66% | 0.78x | WEAK 41/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 2.8868 | 81.09 | +1.81% | 4.22x | 2116 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 2 | XPL/USD ⭐ | 0.04624 | 43.40 | +0.37% | 2.16x | 5454 | STRONG 87/100 | HIGH 60/100 | Consider small entry |
| 3 | WIF/USD ⭐ | 0.1366 | 42.53 | +0.96% | 2.67x | 2107 | STRONG 81/100 | HIGH 66/100 | Consider small entry |
| 4 | ASTER/USD | 0.40232 | 31.80 | +1.19% | 1.33x | 6395 | MODERATE 56/100 | HIGH 66/100 | Watch |

**Same-run overlap:** WIF/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
