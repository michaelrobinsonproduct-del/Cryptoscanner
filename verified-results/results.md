# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T18:52:26.178456+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50129653532
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e354674775e8f598dc7aa935ee897b08c19b3d71 (atomic ledger/results publication)
**Ledger generation:** 4517 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.898e-06 | 110.838 | 95.710 | +7.29% | +0.03% | 2.77x | 7.7 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1488.95 | 106.402 | 99.966 | +9.58% | -0.17% | 1.73x | 0.1 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.120729 | 104.677 | 95.290 | +6.44% | -0.07% | 1.97x | 3.1 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ADA/USD | 0.129936 | 104.066 | 97.613 | +7.87% | +0.15% | 1.57x | 4.8 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 163.9505 | 103.377 | 95.309 | +8.42% | +0.36% | 1.63x | 9.4 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 7.61063 | 102.894 | 98.266 | +9.41% | +0.09% | 1.42x | 3.5 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.77643 | 96.861 | 96.684 | +5.96% | -0.17% | 1.10x | 0.1 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SOL/USD | 57.96 | 96.755 | 99.137 | +7.04% | -0.14% | 0.83x | 1.7 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10371 | 96.509 | 93.727 | +7.35% | +0.48% | 1.04x | 12.5 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | STRONG 78/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0474514 | 94.539 | 89.705 | +7.79% | +0.00% | 1.48x | 0.0 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5763 | 92.424 | 99.132 | +9.38% | +0.05% | 0.30x | 1.7 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03486 | 88.054 | 93.684 | +7.23% | +0.14% | 0.37x | 2.9 | 2026-12-17T18:52:17.573914+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1488.95 | -0.17% | 1.73x |
| 2 | SOL/USD | 99.137 | 57.96 | -0.14% | 0.83x |
| 3 | SUI/USD | 99.132 | 0.5763 | +0.05% | 0.30x |
| 4 | LINK/USD | 98.266 | 7.61063 | +0.09% | 1.42x |
| 5 | ADA/USD | 97.613 | 0.129936 | +0.15% | 1.57x |
| 6 | XRP/USD | 96.684 | 0.77643 | -0.17% | 1.10x |
| 7 | PEPE/USD | 95.710 | 3.898e-06 | +0.03% | 2.77x |
| 8 | TAO/USD | 95.309 | 163.9505 | +0.36% | 1.63x |
| 9 | XLM/USD | 95.290 | 0.120729 | -0.07% | 1.97x |
| 10 | ALGO/USD | 93.727 | 0.10371 | +0.48% | 1.04x |
| 11 | NIGHT/USD | 93.684 | 0.03486 | +0.14% | 0.37x |
| 12 | XDG/USD | 89.705 | 0.0474514 | +0.00% | 1.48x |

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

- Persisted scans: 4517; predictions: 44076; observations: 2730183.
- Matured sampled outcomes across 1/6/24/48h: 130710; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50129653532 · **Generation:** 4517 · **Legacy run:** 50129653532
**Main quote time:** 2026-12-17T18:52:26.178456+00:00 · **Legacy report time:** 2026-12-17T18:53:04.972788+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.898e-06 | 110.84 | +0.03% | 2.77x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1488.95 | 106.40 | -0.17% | 1.73x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD | 0.120729 | 104.68 | -0.07% | 1.97x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | ADA/USD ⭐ | 0.129936 | 104.07 | +0.15% | 1.57x | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD ⭐ | 163.9505 | 103.38 | +0.36% | 1.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD ⭐ | 7.61063 | 102.89 | +0.09% | 1.42x | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD | 0.77643 | 96.86 | -0.17% | 1.10x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 8 | SOL/USD | 57.96 | 96.76 | -0.14% | 0.83x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 9 | ALGO/USD | 0.10371 | 96.51 | +0.48% | 1.04x | STRONG 78/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0474514 | 94.54 | +0.00% | 1.48x | STRONG 82/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.5763 | 92.42 | +0.05% | 0.30x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 12 | NIGHT/USD | 0.03486 | 88.05 | +0.14% | 0.37x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 163.6559 | 97.37 | +0.36% | 1.63x | 9574 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.60743 | 93.22 | +0.09% | 1.42x | 9103 | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | ADA/USD ⭐ | 0.129853 | 91.33 | +0.15% | 1.57x | 11023 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ADA/USD, TAO/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
