# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T05:26:05.899985+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47612512313
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 06cfe2f08523ed22506263c2481147d768658cfe (atomic ledger/results publication)
**Ledger generation:** 3203 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 58.87 | 91.389 | 82.868 | +4.10% | +0.44% | 1.63x | 1.7 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1388.95 | 89.751 | 87.152 | +4.60% | +0.19% | 1.17x | 0.1 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.56 | 88.522 | 75.986 | +3.12% | -0.49% | 4.57x | 1.7 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DRV/USD | 0.3487 | 86.598 | 69.466 | +5.80% | +0.43% | 13.93x | 17.2 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 32.96 | 84.874 | 69.115 | +2.23% | +0.15% | 3.72x | 3.0 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 3.8073 | 80.782 | 64.322 | +1.67% | +0.29% | 7.16x | 4.7 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XMR/USD | 257.85 | 78.086 | 71.599 | +4.17% | +0.29% | 1.51x | 25.2 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.8367 | 74.500 | 57.982 | +0.70% | +0.30% | 2.86x | 3.9 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | PEPE/USD | 3.107e-06 | 74.306 | 71.255 | +3.36% | +0.58% | 1.01x | 6.4 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PEAQ/USD | 0.02011 | 73.536 | 68.498 | +6.57% | -1.37% | 2.19x | 14.9 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 11 | XBT/USD | 43979.6 | 72.693 | 70.473 | +2.21% | +0.23% | 1.11x | 0.0 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.564 | 72.591 | 56.971 | +0.53% | +0.12% | 3.41x | 3.5 | 2026-12-06T05:25:59.746559+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 87.152 | 1388.95 | +0.19% | 1.17x |
| 2 | SOL/USD | 82.868 | 58.87 | +0.44% | 1.63x |
| 3 | HYPE/USD | 75.986 | 60.56 | -0.49% | 4.57x |
| 4 | XMR/USD | 71.599 | 257.85 | +0.29% | 1.51x |
| 5 | PEPE/USD | 71.255 | 3.107e-06 | +0.58% | 1.01x |
| 6 | XBT/USD | 70.473 | 43979.6 | +0.23% | 1.11x |
| 7 | DRV/USD | 69.466 | 0.3487 | +0.43% | 13.93x |
| 8 | LTC/USD | 69.115 | 32.96 | +0.15% | 3.72x |
| 9 | PEAQ/USD | 68.498 | 0.02011 | -1.37% | 2.19x |
| 10 | UNI/USD | 64.322 | 3.8073 | +0.29% | 7.16x |
| 11 | NEAR/USD | 57.982 | 2.8367 | +0.30% | 2.86x |
| 12 | SUI/USD | 56.971 | 0.564 | +0.12% | 3.41x |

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

- Persisted scans: 3203; predictions: 29397; observations: 1942567.
- Matured sampled outcomes across 1/6/24/48h: 82265; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 485 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47612512313 · **Generation:** 3203 · **Legacy run:** 47612512313
**Main quote time:** 2026-12-06T05:26:05.899985+00:00 · **Legacy report time:** 2026-12-06T05:26:40.607759+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 58.87 | 91.39 | +0.44% | 1.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1388.95 | 89.75 | +0.19% | 1.17x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 60.56 | 88.52 | -0.49% | 4.57x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | DRV/USD ⭐ | 0.3487 | 86.60 | +0.43% | 13.93x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 32.96 | 84.87 | +0.15% | 3.72x | STRONG 97/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD | 3.8073 | 80.78 | +0.29% | 7.16x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | XMR/USD ⭐ | 257.85 | 78.09 | +0.29% | 1.51x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 8 | NEAR/USD | 2.8367 | 74.50 | +0.30% | 2.86x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 9 | PEPE/USD ⭐ | 3.107e-06 | 74.31 | +0.58% | 1.01x | STRONG 82/100 | HIGH 62/100 | Watch |
| 10 | PEAQ/USD | 0.02011 | 73.54 | -1.37% | 2.19x | MODERATE 62/100 | VERY_HIGH 83/100 | Do nothing |
| 11 | XBT/USD ⭐ | 43979.6 | 72.69 | +0.23% | 1.11x | STRONG 81/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.564 | 72.59 | +0.12% | 3.41x | STRONG 81/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1388.67 | 100.00 | +0.19% | 1.17x | 102279 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | SOL/USD ⭐ | 58.86 | 100.00 | +0.44% | 1.63x | 78512 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 257.85 | 87.88 | +0.29% | 1.51x | 14767 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | DRV/USD ⭐ | 0.3487 | 83.76 | +0.43% | 13.93x | 6802 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 32.97 | 81.56 | +0.15% | 3.72x | 22245 | STRONG 96/100 | HIGH 55/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.114e-06 | 79.52 | +0.58% | 1.01x | 10204 | STRONG 80/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD ⭐ | 43973.1 | 79.43 | +0.23% | 1.11x | 314184 | STRONG 85/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD, ETH/USD, DRV/USD, LTC/USD, XMR/USD, PEPE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
