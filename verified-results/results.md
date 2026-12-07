# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T12:18:04.182657+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47818018176
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** fd2bb4c8ed8d96aaf49e53d46beae71d8156c039 (atomic ledger/results publication)
**Ledger generation:** 3387 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.644e-06 | 95.079 | 80.559 | +3.85% | +0.69% | 2.11x | 2.7 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 314.41 | 91.101 | 86.768 | +5.43% | +0.82% | 1.03x | 12.4 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | STRONG 76/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ETH/USD | 1473.42 | 88.912 | 75.698 | +2.99% | -0.36% | 4.22x | 0.4 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79569 | 82.264 | 79.044 | +3.44% | -0.45% | 1.55x | 0.1 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | KAS/USD | 0.02731 | 80.903 | 66.087 | +4.68% | -0.04% | 6.91x | 14.6 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XBT/USD | 47406.3 | 69.909 | 70.390 | +2.20% | -0.46% | 1.18x | 0.0 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | VVV/USD | 24.075 | 69.319 | 66.874 | +2.60% | -0.41% | 1.45x | 0.4 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 61.8 | 66.529 | 61.632 | +1.06% | -0.66% | 1.82x | 1.6 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 35.09 | 62.721 | 61.851 | +1.18% | -0.40% | 1.29x | 2.8 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5891 | 62.154 | 56.283 | +0.43% | -0.73% | 1.95x | 3.4 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0496519 | 59.224 | 64.297 | +1.34% | -0.38% | 0.68x | 0.1 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | TRX/USD | 0.265958 | 56.514 | 59.816 | +0.81% | -0.06% | 0.70x | 1.3 | 2026-12-07T12:17:56.226897+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 86.768 | 314.41 | +0.82% | 1.03x |
| 2 | PEPE/USD | 80.559 | 3.644e-06 | +0.69% | 2.11x |
| 3 | XRP/USD | 79.044 | 0.79569 | -0.45% | 1.55x |
| 4 | ETH/USD | 75.698 | 1473.42 | -0.36% | 4.22x |
| 5 | XBT/USD | 70.390 | 47406.3 | -0.46% | 1.18x |
| 6 | VVV/USD | 66.874 | 24.075 | -0.41% | 1.45x |
| 7 | KAS/USD | 66.087 | 0.02731 | -0.04% | 6.91x |
| 8 | XDG/USD | 64.297 | 0.0496519 | -0.38% | 0.68x |
| 9 | LTC/USD | 61.851 | 35.09 | -0.40% | 1.29x |
| 10 | SOL/USD | 61.632 | 61.8 | -0.66% | 1.82x |
| 11 | TRX/USD | 59.816 | 0.265958 | -0.06% | 0.70x |
| 12 | SUI/USD | 56.283 | 0.5891 | -0.73% | 1.95x |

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

- Persisted scans: 3387; predictions: 31568; observations: 2054360.
- Matured sampled outcomes across 1/6/24/48h: 89681; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 613 (sampled only; not a success-rate estimate).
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

**Writer:** 47818018176 · **Generation:** 3387 · **Legacy run:** 47818018176
**Main quote time:** 2026-12-07T12:18:04.182657+00:00 · **Legacy report time:** 2026-12-07T12:18:37.047180+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.644e-06 | 95.08 | +0.69% | 2.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 314.41 | 91.10 | +0.82% | 1.03x | STRONG 86/100 | HIGH 68/100 | Watch |
| 3 | ETH/USD | 1473.42 | 88.91 | -0.36% | 4.22x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.79569 | 82.26 | -0.45% | 1.55x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | KAS/USD | 0.02731 | 80.90 | -0.04% | 6.91x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 6 | XBT/USD | 47406.3 | 69.91 | -0.46% | 1.18x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | VVV/USD | 24.075 | 69.32 | -0.41% | 1.45x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 61.8 | 66.53 | -0.66% | 1.82x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 35.09 | 62.72 | -0.40% | 1.29x | WEAK 41/100 | HIGH 61/100 | Watch |
| 10 | SUI/USD | 0.5891 | 62.15 | -0.73% | 1.95x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.0496519 | 59.22 | -0.38% | 0.68x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | TRX/USD | 0.265958 | 56.51 | -0.06% | 0.70x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 314.42 | 97.46 | +0.82% | 1.03x | 12345 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.643e-06 | 93.34 | +0.69% | 2.11x | 11404 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
