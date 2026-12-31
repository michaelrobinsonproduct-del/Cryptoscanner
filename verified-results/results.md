# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T18:36:46.578594+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53017236572
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 28f2ccaef6a1261824a592404cd318824e0d9a22 (atomic ledger/results publication)
**Ledger generation:** 6076 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1017.44 | 86.007 | 85.457 | +4.53% | +0.41% | 0.85x | 2.5 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 69.75 | 84.141 | 91.438 | +5.41% | +0.26% | 0.14x | 2.9 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003603 | 82.096 | 72.713 | +3.48% | -1.12% | 3.36x | 5.5 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | STRONG 71/100 | HIGH 65/100 | Watch | WATCH |
| 4 | CC/USD | 0.0992 | 73.784 | 65.424 | +1.92% | +0.49% | 1.59x | 6.1 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ACU/USD | 0.1115 | 73.322 | 72.113 | +6.09% | +2.02% | 0.11x | 9.0 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | STRK/USD | 0.0753 | 63.298 | 65.948 | +2.32% | +0.87% | 0.30x | 10.6 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ATOM/USD | 0.9526 | 61.246 | 55.366 | +4.02% | +0.12% | 1.53x | 10.5 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 8 | PAXG/USD | 3562.75 | 56.443 | 52.613 | +1.59% | +0.11% | 1.33x | 1.2 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 9 | QNT/USD | 113.81 | 43.376 | 43.540 | +0.40% | +0.35% | 0.81x | 6.2 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 10 | FIGHT/USD | 0.01716 | 21.406 | 29.254 | +1.72% | -0.35% | 0.39x | 29.1 | 2026-12-31T18:36:38.678166+00:00 | Not calibrated | WEAK 6/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 91.438 | 69.75 | +0.26% | 0.14x |
| 2 | ZEC/USD | 85.457 | 1017.44 | +0.41% | 0.85x |
| 3 | PUMP/USD | 72.713 | 0.003603 | -1.12% | 3.36x |
| 4 | ACU/USD | 72.113 | 0.1115 | +2.02% | 0.11x |
| 5 | STRK/USD | 65.948 | 0.0753 | +0.87% | 0.30x |
| 6 | CC/USD | 65.424 | 0.0992 | +0.49% | 1.59x |
| 7 | ATOM/USD | 55.366 | 0.9526 | +0.12% | 1.53x |
| 8 | PAXG/USD | 52.613 | 3562.75 | +0.11% | 1.33x |
| 9 | QNT/USD | 43.540 | 113.81 | +0.35% | 0.81x |
| 10 | FIGHT/USD | 29.254 | 0.01716 | -0.35% | 0.39x |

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

- Persisted scans: 6076; predictions: 58920; observations: 3669526.
- Matured sampled outcomes across 1/6/24/48h: 181723; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1292 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53017236572 · **Generation:** 6076 · **Legacy run:** 53017236572
**Main quote time:** 2026-12-31T18:36:46.578594+00:00 · **Legacy report time:** 2026-12-31T18:37:20.586555+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 1017.44 | 86.01 | +0.41% | 0.85x | STRONG 73/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD | 69.75 | 84.14 | +0.26% | 0.14x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 3 | PUMP/USD | 0.003603 | 82.10 | -1.12% | 3.36x | STRONG 71/100 | HIGH 65/100 | Watch |
| 4 | CC/USD ⭐ | 0.0992 | 73.78 | +0.49% | 1.59x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | ACU/USD | 0.1115 | 73.32 | +2.02% | 0.11x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 6 | STRK/USD | 0.0753 | 63.30 | +0.87% | 0.30x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 7 | ATOM/USD ⭐ | 0.9526 | 61.25 | +0.12% | 1.53x | STRONG 71/100 | HIGH 66/100 | Watch |
| 8 | PAXG/USD ⭐ | 3562.75 | 56.44 | +0.11% | 1.33x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | QNT/USD | 113.81 | 43.38 | +0.35% | 0.81x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 10 | FIGHT/USD | 0.01716 | 21.41 | -0.35% | 0.39x | WEAK 6/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ATOM/USD ⭐ | 0.9526 | 73.96 | +0.12% | 1.53x | 2849 | STRONG 77/100 | HIGH 66/100 | Watch |
| 2 | CC/USD ⭐ | 0.09921 | 64.01 | +0.49% | 1.59x | 20774 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | PAXG/USD ⭐ | 3562.75 | 60.37 | +0.11% | 1.33x | 3555 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, ATOM/USD, PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
