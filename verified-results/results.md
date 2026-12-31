# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T15:11:29.954095+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52987117988
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea6c8a9db9f9f82b53f681cdab8a4e2eb74f7807 (atomic ledger/results publication)
**Ledger generation:** 6061 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.71 | 105.851 | 99.293 | +6.86% | +0.71% | 1.30x | 1.4 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 1031.21 | 103.668 | 94.066 | +5.94% | -0.24% | 2.08x | 5.0 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07896 | 99.879 | 94.933 | +7.30% | -1.09% | 2.04x | 10.1 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003657 | 97.210 | 81.662 | +5.03% | +0.11% | 7.79x | 8.2 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 40.97 | 81.556 | 67.897 | +2.02% | -0.27% | 7.17x | 2.4 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ATOM/USD | 0.9808 | 80.107 | 71.296 | +7.10% | +0.25% | 1.76x | 13.2 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1628.94 | 74.971 | 68.803 | +2.16% | -0.17% | 1.70x | 2.6 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5598 | 73.226 | 59.652 | +0.79% | -0.29% | 7.58x | 1.8 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ACU/USD | 0.1149 | 72.057 | 71.648 | +9.32% | +1.51% | 0.29x | 17.4 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0471965 | 70.281 | 56.572 | +0.35% | -0.26% | 2.78x | 1.8 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 50465.3 | 62.421 | 62.247 | +1.04% | -0.42% | 1.23x | 0.0 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 12 | CC/USD | 0.09923 | 62.287 | 67.657 | +1.95% | -0.94% | 0.93x | 2.0 | 2026-12-31T15:11:23.644563+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.293 | 70.71 | +0.71% | 1.30x |
| 2 | STRK/USD | 94.933 | 0.07896 | -1.09% | 2.04x |
| 3 | ZEC/USD | 94.066 | 1031.21 | -0.24% | 2.08x |
| 4 | PUMP/USD | 81.662 | 0.003657 | +0.11% | 7.79x |
| 5 | ACU/USD | 71.648 | 0.1149 | +1.51% | 0.29x |
| 6 | ATOM/USD | 71.296 | 0.9808 | +0.25% | 1.76x |
| 7 | ETH/USD | 68.803 | 1628.94 | -0.17% | 1.70x |
| 8 | LTC/USD | 67.897 | 40.97 | -0.27% | 7.17x |
| 9 | CC/USD | 67.657 | 0.09923 | -0.94% | 0.93x |
| 10 | XBT/USD | 62.247 | 50465.3 | -0.42% | 1.23x |
| 11 | SUI/USD | 59.652 | 0.5598 | -0.29% | 7.58x |
| 12 | XDG/USD | 56.572 | 0.0471965 | -0.26% | 2.78x |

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

- Persisted scans: 6061; predictions: 58752; observations: 3660448.
- Matured sampled outcomes across 1/6/24/48h: 180924; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1269 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52987117988 · **Generation:** 6061 · **Legacy run:** 52987117988
**Main quote time:** 2026-12-31T15:11:29.954095+00:00 · **Legacy report time:** 2026-12-31T15:12:20.093647+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.71 | 105.85 | +0.71% | 1.30x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 1031.21 | 103.67 | -0.24% | 2.08x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD | 0.07896 | 99.88 | -1.09% | 2.04x | STRONG 75/100 | VERY_HIGH 71/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.003657 | 97.21 | +0.11% | 7.79x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | LTC/USD | 40.97 | 81.56 | -0.27% | 7.17x | STRONG 71/100 | HIGH 61/100 | Watch |
| 6 | ATOM/USD ⭐ | 0.9808 | 80.11 | +0.25% | 1.76x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 7 | ETH/USD | 1628.94 | 74.97 | -0.17% | 1.70x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.5598 | 73.23 | -0.29% | 7.58x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | ACU/USD | 0.1149 | 72.06 | +1.51% | 0.29x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 10 | XDG/USD | 0.0471965 | 70.28 | -0.26% | 2.78x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 50465.3 | 62.42 | -0.42% | 1.23x | WEAK 41/100 | HIGH 68/100 | Watch |
| 12 | CC/USD | 0.09923 | 62.29 | -0.94% | 0.93x | WEAK 36/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.81 | 100.00 | +0.71% | 1.30x | 18027 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003654 | 90.67 | +0.11% | 7.79x | 7422 | STRONG 95/100 | HIGH 61/100 | Watch |
| 3 | ATOM/USD ⭐ | 0.9815 | 75.52 | +0.25% | 1.76x | 2935 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, PUMP/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
