# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T05:16:41.063040+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51729656903
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0c218d461622224a51dff6a072ab97a23c32c78d (atomic ledger/results publication)
**Ledger generation:** 5346 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03802 | 93.182 | 76.739 | +4.71% | +0.29% | 7.31x | 10.5 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1346 | 80.647 | 71.619 | +2.91% | +0.60% | 1.60x | 7.4 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.81319 | 73.650 | 56.453 | +0.34% | +0.44% | 2.81x | 1.8 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ADA/USD | 0.131796 | 67.103 | 49.808 | +0.61% | +0.46% | 5.62x | 4.8 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.5268 | 65.907 | 72.273 | +6.06% | +0.02% | 0.35x | 5.7 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | CC/USD | 0.08468 | 65.776 | 53.472 | +2.64% | +0.15% | 2.15x | 1.2 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 7 | XBT/USD | 49550 | 61.141 | 60.213 | +0.75% | +0.42% | 0.88x | 0.0 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 61.5 | 60.425 | 57.733 | +0.51% | +0.31% | 1.11x | 1.6 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1568.81 | 58.578 | 58.736 | +0.54% | +0.30% | 0.84x | 0.1 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ZEC/USD | 810.57 | 53.380 | 54.549 | +0.30% | +0.55% | 0.61x | 5.1 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 388.14 | 53.169 | 59.160 | +1.04% | +0.18% | 0.31x | 6.2 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04815 | 51.588 | 36.739 | +0.46% | +0.50% | 2.23x | 4.2 | 2026-12-25T05:16:32.714460+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 76.739 | 0.03802 | +0.29% | 7.31x |
| 2 | ANTS/USD | 72.273 | 0.5268 | +0.02% | 0.35x |
| 3 | ENA/USD | 71.619 | 0.1346 | +0.60% | 1.60x |
| 4 | XBT/USD | 60.213 | 49550 | +0.42% | 0.88x |
| 5 | XMR/USD | 59.160 | 388.14 | +0.18% | 0.31x |
| 6 | ETH/USD | 58.736 | 1568.81 | +0.30% | 0.84x |
| 7 | SOL/USD | 57.733 | 61.5 | +0.31% | 1.11x |
| 8 | XRP/USD | 56.453 | 0.81319 | +0.44% | 2.81x |
| 9 | ZEC/USD | 54.549 | 810.57 | +0.55% | 0.61x |
| 10 | CC/USD | 53.472 | 0.08468 | +0.15% | 2.15x |
| 11 | ADA/USD | 49.808 | 0.131796 | +0.46% | 5.62x |
| 12 | HBAR/USD | 36.739 | 0.04815 | +0.50% | 2.23x |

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

- Persisted scans: 5346; predictions: 51850; observations: 3228448.
- Matured sampled outcomes across 1/6/24/48h: 154134; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51729656903 · **Generation:** 5346 · **Legacy run:** 51729656903
**Main quote time:** 2026-12-25T05:16:41.063040+00:00 · **Legacy report time:** 2026-12-25T05:17:07.341774+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03802 | 93.18 | +0.29% | 7.31x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1346 | 80.65 | +0.60% | 1.60x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.81319 | 73.65 | +0.44% | 2.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ADA/USD | 0.131796 | 67.10 | +0.46% | 5.62x | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | ANTS/USD | 0.5268 | 65.91 | +0.02% | 0.35x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 6 | CC/USD ⭐ | 0.08468 | 65.78 | +0.15% | 2.15x | STRONG 88/100 | HIGH 60/100 | Watch |
| 7 | XBT/USD | 49550 | 61.14 | +0.42% | 0.88x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD ⭐ | 61.5 | 60.42 | +0.31% | 1.11x | STRONG 75/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1568.81 | 58.58 | +0.30% | 0.84x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | ZEC/USD | 810.57 | 53.38 | +0.55% | 0.61x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 388.14 | 53.17 | +0.18% | 0.31x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | HBAR/USD | 0.04815 | 51.59 | +0.50% | 2.23x | STRONG 81/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03802 | 90.29 | +0.29% | 7.31x | 20282 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08467 | 74.62 | +0.15% | 2.15x | 6503 | STRONG 92/100 | HIGH 60/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1343 | 73.44 | +0.60% | 1.60x | 7405 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.81358 | 62.50 | +0.44% | 2.81x | 50707 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 61.53 | 56.80 | +0.31% | 1.11x | 33458 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, ENA/USD, XRP/USD, CC/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
