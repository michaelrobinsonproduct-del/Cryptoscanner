# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T03:11:58.066244+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46566444570
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** f9af8a68d2b2692903651c8285bbd8eeaefafd42 (atomic ledger/results publication)
**Ledger generation:** 2530 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.064 | 113.456 | 94.628 | +6.93% | +3.05% | 1.36x | 10.7 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | XTEN/USD | 0.14 | 87.179 | 78.733 | +5.34% | +0.86% | 1.41x | 21.4 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2994 | 87.160 | 89.000 | +5.16% | +0.86% | 0.38x | 4.2 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002978 | 85.237 | 86.480 | +6.24% | +1.35% | 0.20x | 13.4 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6816 | 69.058 | 67.237 | +1.85% | +0.26% | 1.05x | 1.5 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LINK/USD | 9.38988 | 69.021 | 68.475 | +2.06% | +0.44% | 0.83x | 2.0 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0602666 | 67.591 | 66.471 | +1.66% | -0.17% | 1.20x | 0.2 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | HYPE/USD | 69.17 | 67.190 | 66.635 | +1.77% | +0.49% | 0.81x | 1.4 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1696.08 | 66.495 | 68.689 | +1.96% | +0.46% | 0.55x | 0.1 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.8063 | 63.620 | 70.477 | +8.13% | -1.08% | 0.85x | 22.4 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 11 | SOL/USD | 73.72 | 62.697 | 66.199 | +1.70% | +0.26% | 0.52x | 1.4 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ONDO/USD | 0.2859 | 61.132 | 50.400 | +2.28% | +0.38% | 1.88x | 0.3 | 2026-12-01T03:11:50.328024+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.628 | 26.064 | +3.05% | 1.36x |
| 2 | NEAR/USD | 89.000 | 3.2994 | +0.86% | 0.38x |
| 3 | PUMP/USD | 86.480 | 0.002978 | +1.35% | 0.20x |
| 4 | XTEN/USD | 78.733 | 0.14 | +0.86% | 1.41x |
| 5 | TRUMP/USD | 70.477 | 0.8063 | -1.08% | 0.85x |
| 6 | ETH/USD | 68.689 | 1696.08 | +0.46% | 0.55x |
| 7 | LINK/USD | 68.475 | 9.38988 | +0.44% | 0.83x |
| 8 | SUI/USD | 67.237 | 0.6816 | +0.26% | 1.05x |
| 9 | HYPE/USD | 66.635 | 69.17 | +0.49% | 0.81x |
| 10 | XDG/USD | 66.471 | 0.0602666 | -0.17% | 1.20x |
| 11 | SOL/USD | 66.199 | 73.72 | +0.26% | 0.52x |
| 12 | ONDO/USD | 50.400 | 0.2859 | +0.38% | 1.88x |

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

- Persisted scans: 2530; predictions: 22556; observations: 1533245.
- Matured sampled outcomes across 1/6/24/48h: 59297; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46566444570 · **Generation:** 2530 · **Legacy run:** 46566444570
**Main quote time:** 2026-12-01T03:11:58.066244+00:00 · **Legacy report time:** 2026-12-01T03:13:05.502423+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.064 | 113.46 | +3.05% | 1.36x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | XTEN/USD | 0.14 | 87.18 | +0.86% | 1.41x | STRONG 79/100 | HIGH 67/100 | Watch |
| 3 | NEAR/USD | 3.2994 | 87.16 | +0.86% | 0.38x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 4 | PUMP/USD | 0.002978 | 85.24 | +1.35% | 0.20x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 5 | SUI/USD ⭐ | 0.6816 | 69.06 | +0.26% | 1.05x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | LINK/USD | 9.38988 | 69.02 | +0.44% | 0.83x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | XDG/USD | 0.0602666 | 67.59 | -0.17% | 1.20x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | HYPE/USD | 69.17 | 67.19 | +0.49% | 0.81x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1696.08 | 66.50 | +0.46% | 0.55x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRUMP/USD | 0.8063 | 63.62 | -1.08% | 0.85x | WEAK 27/100 | VERY_HIGH 84/100 | Do nothing |
| 11 | SOL/USD | 73.72 | 62.70 | +0.26% | 0.52x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | ONDO/USD | 0.2859 | 61.13 | +0.38% | 1.88x | STRONG 76/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.053 | 94.43 | +3.05% | 1.36x | 10116 | STRONG 100/100 | HIGH 65/100 | Watch |
| 2 | USELESS/USD | 0.08825 | 83.74 | +3.10% | 1.43x | 2746 | STRONG 77/100 | VERY_HIGH 77/100 | Watch |
| 3 | ENA/USD | 0.1078 | 80.24 | +0.65% | 8.72x | 2267 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.681 | 68.28 | +0.26% | 1.05x | 6633 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
