# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T20:57:41.510288+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49390425594
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 253fa4d861a9868b61cc032c04dc9438181cea07 (atomic ledger/results publication)
**Ledger generation:** 4158 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0073 | 88.047 | 78.452 | +7.99% | -1.08% | 3.17x | 13.7 | 2026-12-14T20:57:34.335233+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.61 | 74.021 | 56.012 | +0.26% | +0.60% | 2.96x | 1.6 | 2026-12-14T20:57:34.335233+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.04036 | 72.503 | 67.226 | +5.08% | -1.94% | 7.41x | 19.9 | 2026-12-14T20:57:34.335233+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | SYN/USD | 0.0691 | 69.374 | 60.793 | +5.34% | -1.28% | 3.72x | 14.5 | 2026-12-14T20:57:34.335233+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | SAPIEN/USD | 0.03821 | 64.587 | 71.764 | +6.23% | -0.39% | 0.48x | 7.9 | 2026-12-14T20:57:34.335233+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | TRX/USD | 0.277932 | 44.698 | 41.189 | +0.63% | -0.04% | 1.37x | 1.3 | 2026-12-14T20:57:34.335233+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.07069 | 44.155 | 38.071 | +0.80% | +0.30% | 1.46x | 5.7 | 2026-12-14T20:57:34.335233+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 78.452 | 0.0073 | -1.08% | 3.17x |
| 2 | SAPIEN/USD | 71.764 | 0.03821 | -0.39% | 0.48x |
| 3 | STRK/USD | 67.226 | 0.04036 | -1.94% | 7.41x |
| 4 | SYN/USD | 60.793 | 0.0691 | -1.28% | 3.72x |
| 5 | HYPE/USD | 56.012 | 61.61 | +0.60% | 2.96x |
| 6 | TRX/USD | 41.189 | 0.277932 | -0.04% | 1.37x |
| 7 | CC/USD | 38.071 | 0.07069 | +0.30% | 1.46x |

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

- Persisted scans: 4158; predictions: 40017; observations: 2515462.
- Matured sampled outcomes across 1/6/24/48h: 119050; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49390425594 · **Generation:** 4158 · **Legacy run:** 49390425594
**Main quote time:** 2026-12-14T20:57:41.510288+00:00 · **Legacy report time:** 2026-12-14T20:58:06.067842+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0073 | 88.05 | -1.08% | 3.17x | MODERATE 69/100 | VERY_HIGH 71/100 | Watch |
| 2 | HYPE/USD ⭐ | 61.61 | 74.02 | +0.60% | 2.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD | 0.04036 | 72.50 | -1.94% | 7.41x | MODERATE 61/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | SYN/USD | 0.0691 | 69.37 | -1.28% | 3.72x | MODERATE 60/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | SAPIEN/USD | 0.03821 | 64.59 | -0.39% | 0.48x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 6 | TRX/USD | 0.277932 | 44.70 | -0.04% | 1.37x | WEAK 42/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.07069 | 44.16 | +0.30% | 1.46x | MODERATE 67/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.68 | 59.66 | +0.60% | 2.96x | 13772 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
