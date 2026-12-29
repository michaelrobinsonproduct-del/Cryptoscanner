# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T08:58:26.466745+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52485847314
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ae5b6ea9230cbf4b9693e52d6c37a232da66a2fd (atomic ledger/results publication)
**Ledger generation:** 5780 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.487 | 82.242 | 81.612 | +4.82% | +0.17% | 0.98x | 14.3 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.309 | 73.572 | 60.201 | +4.99% | +0.68% | 2.00x | 12.9 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | ZAMA/USD | 0.03006 | 72.616 | 56.283 | +3.87% | +0.27% | 11.76x | 3.3 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | KMNO/USD | 0.01903 | 60.349 | 73.614 | +8.31% | -1.82% | 0.58x | 5.3 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | WEAK 35/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00041216 | 59.946 | 64.705 | +10.86% | +0.39% | 0.33x | 24.8 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | LINK/USD | 7.62612 | 55.200 | 44.594 | +0.59% | +0.16% | 1.98x | 2.9 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2251 | 50.874 | 58.976 | +0.86% | -0.15% | 0.26x | 4.0 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.10833 | 45.721 | 51.580 | +1.61% | +0.08% | 0.37x | 10.2 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.0459 | 45.247 | 44.249 | +1.01% | -0.02% | 1.11x | 4.4 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5577 | 44.327 | 53.630 | +0.31% | -0.05% | 0.10x | 1.8 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.08901 | 40.245 | 44.559 | +0.58% | +0.19% | 0.47x | 4.5 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.72075 | 40.048 | 41.542 | +0.36% | +0.05% | 0.83x | 8.9 | 2026-12-29T08:58:20.129070+00:00 | Not calibrated | WEAK 40/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 81.612 | 38.487 | +0.17% | 0.98x |
| 2 | KMNO/USD | 73.614 | 0.01903 | -1.82% | 0.58x |
| 3 | AKE/USD | 64.705 | 0.00041216 | +0.39% | 0.33x |
| 4 | GRASS/USD | 60.201 | 0.309 | +0.68% | 2.00x |
| 5 | NEAR/USD | 58.976 | 2.2251 | -0.15% | 0.26x |
| 6 | ZAMA/USD | 56.283 | 0.03006 | +0.27% | 11.76x |
| 7 | SUI/USD | 53.630 | 0.5577 | -0.05% | 0.10x |
| 8 | ALGO/USD | 51.580 | 0.10833 | +0.08% | 0.37x |
| 9 | LINK/USD | 44.594 | 7.62612 | +0.16% | 1.98x |
| 10 | CC/USD | 44.559 | 0.08901 | +0.19% | 0.47x |
| 11 | HBAR/USD | 44.249 | 0.0459 | -0.02% | 1.11x |
| 12 | DGAI/USD | 41.542 | 0.72075 | +0.05% | 0.83x |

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

- Persisted scans: 5780; predictions: 55452; observations: 3490520.
- Matured sampled outcomes across 1/6/24/48h: 168855; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1145 (sampled only; not a success-rate estimate).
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

**Writer:** 52485847314 · **Generation:** 5780 · **Legacy run:** 52485847314
**Main quote time:** 2026-12-29T08:58:26.466745+00:00 · **Legacy report time:** 2026-12-29T08:59:09.294756+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.487 | 82.24 | +0.17% | 0.98x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.309 | 73.57 | +0.68% | 2.00x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 3 | ZAMA/USD ⭐ | 0.03006 | 72.62 | +0.27% | 11.76x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | KMNO/USD | 0.01903 | 60.35 | -1.82% | 0.58x | WEAK 35/100 | EXTREME 92/100 | Do nothing |
| 5 | AKE/USD | 0.00041216 | 59.95 | +0.39% | 0.33x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 6 | LINK/USD | 7.62612 | 55.20 | +0.16% | 1.98x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 2.2251 | 50.87 | -0.15% | 0.26x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ALGO/USD | 0.10833 | 45.72 | +0.08% | 0.37x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 9 | HBAR/USD | 0.0459 | 45.25 | -0.02% | 1.11x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | SUI/USD | 0.5577 | 44.33 | -0.05% | 0.10x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | CC/USD | 0.08901 | 40.24 | +0.19% | 0.47x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 12 | DGAI/USD | 0.72075 | 40.05 | +0.05% | 0.83x | WEAK 40/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.03009 | 76.96 | +0.27% | 11.76x | 1393 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | GRASS/USD ⭐ | 0.309 | 63.47 | +0.68% | 2.00x | 1010 | STRONG 82/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** GRASS/USD, ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
