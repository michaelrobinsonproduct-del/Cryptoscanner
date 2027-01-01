# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T21:32:49.522101+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53201886667
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f3da198e0890501a5c00e5ad60a25c09b721eda1 (atomic ledger/results publication)
**Ledger generation:** 6187 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.265 | 99.152 | 95.964 | +7.27% | -1.33% | 1.98x | 8.1 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | QNT/USD | 126.82 | 85.531 | 91.122 | +10.98% | +0.19% | 0.35x | 11.0 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5897 | 85.061 | 77.034 | +3.70% | -0.94% | 2.27x | 7.7 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 71.61 | 82.687 | 69.908 | +2.33% | -0.44% | 3.69x | 2.8 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04167 | 64.328 | 53.613 | +2.71% | -0.86% | 11.91x | 2.4 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.7561 | 63.957 | 64.323 | +3.66% | -0.72% | 1.32x | 11.8 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4255 | 61.721 | 44.787 | +1.82% | +0.39% | 3.79x | 5.6 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 8 | DRIFT/USD | 0.00636 | 58.842 | 68.261 | +6.34% | -0.48% | 0.30x | 14.2 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | MON/USD | 0.00875 | 49.794 | 36.500 | +1.04% | -0.34% | 4.80x | 11.5 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | ENA/USD | 0.126 | 48.772 | 63.130 | +3.11% | -1.33% | 0.23x | 7.9 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | ONDO/USD | 0.136 | 47.840 | 36.811 | +1.24% | -0.79% | 4.33x | 11.8 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | TON/USD | 0.7 | 44.540 | 33.795 | +1.30% | -0.85% | 6.75x | 14.3 | 2027-01-01T21:32:41.120515+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.964 | 37.265 | -1.33% | 1.98x |
| 2 | QNT/USD | 91.122 | 126.82 | +0.19% | 0.35x |
| 3 | NEAR/USD | 77.034 | 2.5897 | -0.94% | 2.27x |
| 4 | HYPE/USD | 69.908 | 71.61 | -0.44% | 3.69x |
| 5 | DRIFT/USD | 68.261 | 0.00636 | -0.48% | 0.30x |
| 6 | DGAI/USD | 64.323 | 0.7561 | -0.72% | 1.32x |
| 7 | ENA/USD | 63.130 | 0.126 | -1.33% | 0.23x |
| 8 | NIGHT/USD | 53.613 | 0.04167 | -0.86% | 11.91x |
| 9 | PEARL/USD | 44.787 | 1.4255 | +0.39% | 3.79x |
| 10 | ONDO/USD | 36.811 | 0.136 | -0.79% | 4.33x |
| 11 | MON/USD | 36.500 | 0.00875 | -0.34% | 4.80x |
| 12 | TON/USD | 33.795 | 0.7 | -0.85% | 6.75x |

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

- Persisted scans: 6187; predictions: 60135; observations: 3736761.
- Matured sampled outcomes across 1/6/24/48h: 187248; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1408 (sampled only; not a success-rate estimate).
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

**Writer:** 53201886667 · **Generation:** 6187 · **Legacy run:** 53201886667
**Main quote time:** 2027-01-01T21:32:49.522101+00:00 · **Legacy report time:** 2027-01-01T21:33:27.205503+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 37.265 | 99.15 | -1.33% | 1.98x | STRONG 70/100 | HIGH 65/100 | Do nothing |
| 2 | QNT/USD | 126.82 | 85.53 | +0.19% | 0.35x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD | 2.5897 | 85.06 | -0.94% | 2.27x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 71.61 | 82.69 | -0.44% | 3.69x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.04167 | 64.33 | -0.86% | 11.91x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 6 | DGAI/USD | 0.7561 | 63.96 | -0.72% | 1.32x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.4255 | 61.72 | +0.39% | 3.79x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 8 | DRIFT/USD | 0.00636 | 58.84 | -0.48% | 0.30x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 9 | MON/USD | 0.00875 | 49.79 | -0.34% | 4.80x | MODERATE 50/100 | VERY_HIGH 72/100 | Watch |
| 10 | ENA/USD | 0.126 | 48.77 | -1.33% | 0.23x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | ONDO/USD | 0.136 | 47.84 | -0.79% | 4.33x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 12 | TON/USD | 0.7 | 44.54 | -0.85% | 6.75x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4255 | 62.51 | +0.39% | 3.79x | 6592 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
