# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T00:55:26.351148+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49944968323
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a1ee47da60e326b009a2a44724d15403542391c9 (atomic ledger/results publication)
**Ledger generation:** 4440 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.77 | 78.732 | 64.688 | +1.94% | +0.68% | 2.06x | 7.7 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 44354 | 75.942 | 60.927 | +0.85% | +0.00% | 3.75x | 0.0 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1369.27 | 75.655 | 60.352 | +0.77% | +0.06% | 2.87x | 0.1 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03314 | 70.220 | 53.554 | +1.94% | +0.49% | 2.42x | 9.1 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | VVV/USD | 24.956 | 64.235 | 51.548 | +0.94% | -0.46% | 5.46x | 8.4 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.665e-06 | 63.847 | 49.799 | +0.88% | -0.19% | 12.44x | 8.2 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 54.4 | 59.216 | 57.312 | +0.46% | +0.06% | 1.16x | 1.8 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.732 | 58.889 | 46.234 | +0.86% | -0.47% | 3.14x | 1.7 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 6.9744 | 55.918 | 42.286 | +0.27% | -0.27% | 4.98x | 3.5 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SKY/USD | 0.04191 | 44.035 | 31.409 | +0.46% | -0.47% | 19.64x | 7.2 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SENT/USD | 0.027284 | 41.136 | 33.523 | +1.16% | -0.41% | 1.97x | 12.4 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | XDG/USD | 0.044178 | 38.773 | 44.634 | +0.35% | -0.12% | 0.47x | 2.9 | 2026-12-17T00:55:17.317697+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 64.688 | 64.77 | +0.68% | 2.06x |
| 2 | XBT/USD | 60.927 | 44354 | +0.00% | 3.75x |
| 3 | ETH/USD | 60.352 | 1369.27 | +0.06% | 2.87x |
| 4 | SOL/USD | 57.312 | 54.4 | +0.06% | 1.16x |
| 5 | NIGHT/USD | 53.554 | 0.03314 | +0.49% | 2.42x |
| 6 | VVV/USD | 51.548 | 24.956 | -0.46% | 5.46x |
| 7 | PEPE/USD | 49.799 | 3.665e-06 | -0.19% | 12.44x |
| 8 | AVAX/USD | 46.234 | 5.732 | -0.47% | 3.14x |
| 9 | XDG/USD | 44.634 | 0.044178 | -0.12% | 0.47x |
| 10 | LINK/USD | 42.286 | 6.9744 | -0.27% | 4.98x |
| 11 | SENT/USD | 33.523 | 0.027284 | -0.41% | 1.97x |
| 12 | SKY/USD | 31.409 | 0.04191 | -0.47% | 19.64x |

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

- Persisted scans: 4440; predictions: 43152; observations: 2684093.
- Matured sampled outcomes across 1/6/24/48h: 127102; gap abstentions: 40505. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49944968323 · **Generation:** 4440 · **Legacy run:** 49944968323
**Main quote time:** 2026-12-17T00:55:26.351148+00:00 · **Legacy report time:** 2026-12-17T00:55:58.762309+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.77 | 78.73 | +0.68% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD | 44354 | 75.94 | +0.00% | 3.75x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1369.27 | 75.66 | +0.06% | 2.87x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.03314 | 70.22 | +0.49% | 2.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | VVV/USD | 24.956 | 64.23 | -0.46% | 5.46x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.665e-06 | 63.85 | -0.19% | 12.44x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD ⭐ | 54.4 | 59.22 | +0.06% | 1.16x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 8 | AVAX/USD | 5.732 | 58.89 | -0.47% | 3.14x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 6.9744 | 55.92 | -0.27% | 4.98x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | SKY/USD | 0.04191 | 44.03 | -0.47% | 19.64x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 11 | SENT/USD | 0.027284 | 41.14 | -0.41% | 1.97x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 12 | XDG/USD | 0.044178 | 38.77 | -0.12% | 0.47x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.77 | 78.44 | +0.68% | 2.06x | 15236 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1369.27 | 68.74 | +0.06% | 2.87x | 52300 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.03305 | 57.78 | +0.49% | 2.42x | 19308 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 54.41 | 54.90 | +0.06% | 1.16x | 29532 | MODERATE 62/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, ETH/USD, NIGHT/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
