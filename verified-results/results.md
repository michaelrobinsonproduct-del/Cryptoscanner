# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T08:23:24.589284+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49496222194
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a6d26abeee5032b493e43f06627ea4e64c36969d (atomic ledger/results publication)
**Ledger generation:** 4227 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03488 | 81.837 | 56.895 | +1.37% | +1.99% | 3.36x | 2.9 | 2026-12-15T08:23:20.386324+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00768 | 65.177 | 67.127 | +5.64% | +0.66% | 0.48x | 26.2 | 2026-12-15T08:23:20.386324+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09263 | 62.848 | 50.479 | +1.79% | -0.53% | 2.66x | 16.2 | 2026-12-15T08:23:20.386324+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 4 | CC/USD | 0.07087 | 58.776 | 41.508 | +1.32% | +0.45% | 4.81x | 9.9 | 2026-12-15T08:23:20.386324+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1001 | 38.931 | 42.575 | +0.60% | +0.40% | 0.43x | 10.0 | 2026-12-15T08:23:20.386324+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XAUT/USD | 3685.5 | 36.139 | 37.988 | +1.06% | -0.07% | 0.85x | 4.9 | 2026-12-15T08:23:20.386324+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | QNT/USD | 112.36 | 31.630 | 38.435 | +1.05% | -0.50% | 0.57x | 24.3 | 2026-12-15T08:23:20.386324+00:00 | Not calibrated | WEAK 11/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | ICNT/USD | 0.4469 | 21.110 | 31.943 | +2.45% | -0.60% | 0.22x | 44.6 | 2026-12-15T08:23:20.386324+00:00 | Not calibrated | WEAK 1/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 67.127 | 0.00768 | +0.66% | 0.48x |
| 2 | NIGHT/USD | 56.895 | 0.03488 | +1.99% | 3.36x |
| 3 | ALGO/USD | 50.479 | 0.09263 | -0.53% | 2.66x |
| 4 | ENA/USD | 42.575 | 0.1001 | +0.40% | 0.43x |
| 5 | CC/USD | 41.508 | 0.07087 | +0.45% | 4.81x |
| 6 | QNT/USD | 38.435 | 112.36 | -0.50% | 0.57x |
| 7 | XAUT/USD | 37.988 | 3685.5 | -0.07% | 0.85x |
| 8 | ICNT/USD | 31.943 | 0.4469 | -0.60% | 0.22x |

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

- Persisted scans: 4227; predictions: 40636; observations: 2556999.
- Matured sampled outcomes across 1/6/24/48h: 121388; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 981 (sampled only; not a success-rate estimate).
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

**Writer:** 49496222194 · **Generation:** 4227 · **Legacy run:** 49496222194
**Main quote time:** 2026-12-15T08:23:24.589284+00:00 · **Legacy report time:** 2026-12-15T08:23:56.501454+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03488 | 81.84 | +1.99% | 3.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00768 | 65.18 | +0.66% | 0.48x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 3 | ALGO/USD | 0.09263 | 62.85 | -0.53% | 2.66x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 4 | CC/USD ⭐ | 0.07087 | 58.78 | +0.45% | 4.81x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | ENA/USD | 0.1001 | 38.93 | +0.40% | 0.43x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | XAUT/USD | 3685.5 | 36.14 | -0.07% | 0.85x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | QNT/USD | 112.36 | 31.63 | -0.50% | 0.57x | WEAK 11/100 | EXTREME 88/100 | Do nothing |
| 8 | ICNT/USD | 0.4469 | 21.11 | -0.60% | 0.22x | WEAK 1/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03488 | 72.87 | +1.99% | 3.36x | 19495 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.07087 | 51.50 | +0.45% | 4.81x | 5480 | STRONG 86/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
