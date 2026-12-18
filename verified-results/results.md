# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T22:16:57.111145+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50398803273
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c6235659871c351d6d3c984026e0ff61cf000e0d (atomic ledger/results publication)
**Ledger generation:** 4622 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1525.12 | 112.701 | 98.705 | +6.25% | -0.20% | 3.37x | 0.1 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5929 | 111.757 | 97.094 | +6.25% | -0.07% | 12.44x | 3.4 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 66.25 | 110.523 | 95.372 | +5.98% | +0.03% | 4.74x | 3.0 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3629 | 107.110 | 94.031 | +5.97% | -0.38% | 5.98x | 5.5 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 7.84366 | 104.756 | 89.074 | +5.29% | +0.14% | 9.31x | 6.0 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0481583 | 99.152 | 84.016 | +5.55% | +0.03% | 14.71x | 0.4 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 7 | UNI/USD | 4.3953 | 98.105 | 82.089 | +10.61% | +0.20% | 3.29x | 9.1 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 58.22 | 95.814 | 81.501 | +3.91% | -0.14% | 7.34x | 1.7 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 9 | VVV/USD | 28.474 | 88.627 | 94.733 | +9.15% | -1.42% | 1.10x | 10.5 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 10 | XBT/USD | 45915.7 | 86.945 | 72.829 | +2.55% | -0.18% | 4.20x | 0.0 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 11 | MON/USD | 0.00885 | 82.398 | 83.587 | +11.04% | -0.68% | 1.22x | 22.6 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.10625 | 78.181 | 79.974 | +4.11% | +1.04% | 0.30x | 7.5 | 2026-12-18T22:16:51.055740+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 98.705 | 1525.12 | -0.20% | 3.37x |
| 2 | SUI/USD | 97.094 | 0.5929 | -0.07% | 12.44x |
| 3 | HYPE/USD | 95.372 | 66.25 | +0.03% | 4.74x |
| 4 | VVV/USD | 94.733 | 28.474 | -1.42% | 1.10x |
| 5 | NEAR/USD | 94.031 | 2.3629 | -0.38% | 5.98x |
| 6 | LINK/USD | 89.074 | 7.84366 | +0.14% | 9.31x |
| 7 | XDG/USD | 84.016 | 0.0481583 | +0.03% | 14.71x |
| 8 | MON/USD | 83.587 | 0.00885 | -0.68% | 1.22x |
| 9 | UNI/USD | 82.089 | 4.3953 | +0.20% | 3.29x |
| 10 | SOL/USD | 81.501 | 58.22 | -0.14% | 7.34x |
| 11 | ALGO/USD | 79.974 | 0.10625 | +1.04% | 0.30x |
| 12 | XBT/USD | 72.829 | 45915.7 | -0.18% | 4.20x |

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

- Persisted scans: 4622; predictions: 45328; observations: 2793183.
- Matured sampled outcomes across 1/6/24/48h: 134878; gap abstentions: 42539. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50398803273 · **Generation:** 4622 · **Legacy run:** 50398803273
**Main quote time:** 2026-12-18T22:16:57.111145+00:00 · **Legacy report time:** 2026-12-18T22:17:23.737489+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1525.12 | 112.70 | -0.20% | 3.37x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.5929 | 111.76 | -0.07% | 12.44x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 66.25 | 110.52 | +0.03% | 4.74x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 2.3629 | 107.11 | -0.38% | 5.98x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD ⭐ | 7.84366 | 104.76 | +0.14% | 9.31x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0481583 | 99.15 | +0.03% | 14.71x | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | UNI/USD | 4.3953 | 98.11 | +0.20% | 3.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD | 58.22 | 95.81 | -0.14% | 7.34x | STRONG 78/100 | HIGH 61/100 | Watch |
| 9 | VVV/USD | 28.474 | 88.63 | -1.42% | 1.10x | MODERATE 49/100 | VERY_HIGH 78/100 | Do nothing |
| 10 | XBT/USD | 45915.7 | 86.94 | -0.18% | 4.20x | STRONG 73/100 | HIGH 61/100 | Watch |
| 11 | MON/USD | 0.00885 | 82.40 | -0.68% | 1.22x | WEAK 41/100 | VERY_HIGH 80/100 | Watch |
| 12 | ALGO/USD | 0.10625 | 78.18 | +1.04% | 0.30x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.84366 | 100.00 | +0.14% | 9.31x | 6473 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 680.18 | 91.11 | +0.41% | 3.72x | 24954 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD | 42.35 | 90.46 | +0.33% | 16.78x | 15538 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | AAVE/USD | 97.01 | 89.03 | +0.35% | 24.47x | 3805 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
