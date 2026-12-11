# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T03:40:55.661466+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48706814105
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 70964bc41c76e2b42b0e6851700b60e4402521e5 (atomic ledger/results publication)
**Ledger generation:** 3754 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 36.64 | 63.602 | 65.486 | +1.69% | +0.47% | 0.58x | 2.7 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CAP/USD | 0.101813 | 58.842 | 46.808 | +1.50% | +1.07% | 1.67x | 6.1 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1452.5 | 58.385 | 57.025 | +0.29% | +0.40% | 0.93x | 0.1 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04312 | 55.669 | 53.411 | +2.33% | -2.55% | 3.15x | 9.3 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 58/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.09774 | 55.559 | 59.457 | +1.22% | +0.57% | 0.33x | 8.2 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XMR/USD | 349.35 | 55.379 | 58.229 | +1.71% | +0.25% | 0.59x | 10.0 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | FET/USD | 0.0883 | 50.469 | 51.323 | +2.32% | +0.46% | 0.69x | 11.3 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.671e-06 | 45.060 | 39.778 | +0.30% | +0.33% | 1.36x | 2.7 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.04718 | 44.203 | 47.239 | +0.61% | +0.38% | 0.51x | 0.1 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1074 | 43.585 | 38.898 | +1.70% | +1.32% | 0.81x | 9.3 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5732 | 42.082 | 50.520 | +0.53% | +0.10% | 0.10x | 3.5 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SENT/USD | 0.02346 | 40.818 | 34.161 | +1.08% | +0.64% | 1.34x | 8.5 | 2026-12-11T03:40:47.405903+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 65.486 | 36.64 | +0.47% | 0.58x |
| 2 | ALGO/USD | 59.457 | 0.09774 | +0.57% | 0.33x |
| 3 | XMR/USD | 58.229 | 349.35 | +0.25% | 0.59x |
| 4 | ETH/USD | 57.025 | 1452.5 | +0.40% | 0.93x |
| 5 | STRK/USD | 53.411 | 0.04312 | -2.55% | 3.15x |
| 6 | FET/USD | 51.323 | 0.0883 | +0.46% | 0.69x |
| 7 | SUI/USD | 50.520 | 0.5732 | +0.10% | 0.10x |
| 8 | XDG/USD | 47.239 | 0.04718 | +0.38% | 0.51x |
| 9 | CAP/USD | 46.808 | 0.101813 | +1.07% | 1.67x |
| 10 | PEPE/USD | 39.778 | 3.671e-06 | +0.33% | 1.36x |
| 11 | PONS/USD | 38.898 | 0.1074 | +1.32% | 0.81x |
| 12 | SENT/USD | 34.161 | 0.02346 | +0.64% | 1.34x |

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

- Persisted scans: 3754; predictions: 35302; observations: 2272739.
- Matured sampled outcomes across 1/6/24/48h: 100363; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 668 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48706814105 · **Generation:** 3754 · **Legacy run:** 48706814105
**Main quote time:** 2026-12-11T03:40:55.661466+00:00 · **Legacy report time:** 2026-12-11T03:41:33.055822+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 36.64 | 63.60 | +0.47% | 0.58x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 2 | CAP/USD ⭐ | 0.101813 | 58.84 | +1.07% | 1.67x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD | 1452.5 | 58.39 | +0.40% | 0.93x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.04312 | 55.67 | -2.55% | 3.15x | MODERATE 58/100 | HIGH 65/100 | Do nothing |
| 5 | ALGO/USD | 0.09774 | 55.56 | +0.57% | 0.33x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | XMR/USD | 349.35 | 55.38 | +0.25% | 0.59x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 7 | FET/USD | 0.0883 | 50.47 | +0.46% | 0.69x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 8 | PEPE/USD ⭐ | 3.671e-06 | 45.06 | +0.33% | 1.36x | STRONG 78/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.04718 | 44.20 | +0.38% | 0.51x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | PONS/USD | 0.1074 | 43.59 | +1.32% | 0.81x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 11 | SUI/USD | 0.5732 | 42.08 | +0.10% | 0.10x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 12 | SENT/USD | 0.02346 | 40.82 | +0.64% | 1.34x | MODERATE 65/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.101922 | 55.63 | +1.07% | 1.67x | 9943 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 2 | BNB/USD | 441.43 | 49.01 | +0.44% | 6.18x | 3764 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.671e-06 | 43.01 | +0.33% | 1.36x | 3279 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CAP/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
