# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T08:02:32.146908+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47776347878
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0c37825dbd3c82ddd079e3cc7ce5a473979a16d5 (atomic ledger/results publication)
**Ledger generation:** 3362 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.79069 | 89.038 | 74.304 | +2.79% | -0.05% | 3.18x | 0.5 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 24.97 | 88.254 | 90.800 | +6.41% | +0.60% | 0.45x | 4.4 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XBT/USD | 48037.5 | 85.888 | 79.915 | +3.56% | +0.24% | 1.48x | 0.0 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1494.41 | 84.060 | 86.138 | +4.45% | +0.37% | 0.61x | 0.1 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LINK/USD | 7.65648 | 80.379 | 63.250 | +1.48% | +0.43% | 3.07x | 4.2 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PEPE/USD | 3.668e-06 | 79.741 | 82.626 | +4.53% | -1.19% | 1.31x | 8.2 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | MODERATE 60/100 | HIGH 65/100 | Watch | WATCH |
| 7 | TAO/USD | 158.7952 | 79.172 | 68.139 | +2.34% | +0.72% | 1.74x | 6.5 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XMR/USD | 310.15 | 78.522 | 77.330 | +4.00% | +0.05% | 1.10x | 11.3 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TRX/USD | 0.265434 | 72.853 | 57.177 | +0.62% | +0.14% | 4.05x | 2.3 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 10 | INJ/USD | 5.328 | 67.643 | 53.298 | +0.30% | +0.25% | 2.31x | 5.6 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0500781 | 66.715 | 70.037 | +2.21% | +0.19% | 0.57x | 0.8 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SOL/USD | 61.92 | 62.738 | 62.198 | +1.26% | +0.21% | 0.95x | 3.2 | 2026-12-07T08:02:24.289020+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.800 | 24.97 | +0.60% | 0.45x |
| 2 | ETH/USD | 86.138 | 1494.41 | +0.37% | 0.61x |
| 3 | PEPE/USD | 82.626 | 3.668e-06 | -1.19% | 1.31x |
| 4 | XBT/USD | 79.915 | 48037.5 | +0.24% | 1.48x |
| 5 | XMR/USD | 77.330 | 310.15 | +0.05% | 1.10x |
| 6 | XRP/USD | 74.304 | 0.79069 | -0.05% | 3.18x |
| 7 | XDG/USD | 70.037 | 0.0500781 | +0.19% | 0.57x |
| 8 | TAO/USD | 68.139 | 158.7952 | +0.72% | 1.74x |
| 9 | LINK/USD | 63.250 | 7.65648 | +0.43% | 3.07x |
| 10 | SOL/USD | 62.198 | 61.92 | +0.21% | 0.95x |
| 11 | TRX/USD | 57.177 | 0.265434 | +0.14% | 4.05x |
| 12 | INJ/USD | 53.298 | 5.328 | +0.25% | 2.31x |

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

- Persisted scans: 3362; predictions: 31268; observations: 2039160.
- Matured sampled outcomes across 1/6/24/48h: 88519; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47776347878 · **Generation:** 3362 · **Legacy run:** 47776347878
**Main quote time:** 2026-12-07T08:02:32.146908+00:00 · **Legacy report time:** 2026-12-07T08:02:58.861274+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.79069 | 89.04 | -0.05% | 3.18x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 24.97 | 88.25 | +0.60% | 0.45x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 3 | XBT/USD ⭐ | 48037.5 | 85.89 | +0.24% | 1.48x | STRONG 98/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD | 1494.41 | 84.06 | +0.37% | 0.61x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 5 | LINK/USD | 7.65648 | 80.38 | +0.43% | 3.07x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | PEPE/USD | 3.668e-06 | 79.74 | -1.19% | 1.31x | MODERATE 60/100 | HIGH 65/100 | Watch |
| 7 | TAO/USD ⭐ | 158.7952 | 79.17 | +0.72% | 1.74x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | XMR/USD | 310.15 | 78.52 | +0.05% | 1.10x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 9 | TRX/USD | 0.265434 | 72.85 | +0.14% | 4.05x | STRONG 81/100 | HIGH 55/100 | Watch |
| 10 | INJ/USD | 5.328 | 67.64 | +0.25% | 2.31x | STRONG 89/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD | 0.0500781 | 66.72 | +0.19% | 0.57x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | SOL/USD | 61.92 | 62.74 | +0.21% | 0.95x | MODERATE 61/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48003.5 | 96.44 | +0.24% | 1.48x | 192353 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ATOM/USD | 1.0848 | 79.10 | +0.57% | 4.78x | 3694 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 158.7952 | 73.36 | +0.72% | 1.74x | 10739 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
