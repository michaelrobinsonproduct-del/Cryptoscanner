# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T01:52:54.273855+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50709477404
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 24744a569db83e069ce7c9e2ab48c2579b4df50b (atomic ledger/results publication)
**Ledger generation:** 4834 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10882 | 64.213 | 67.063 | +2.38% | +0.38% | 0.53x | 9.2 | 2026-12-21T01:52:49.307199+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | STRK/USD | 0.05405 | 51.421 | 46.958 | +0.39% | +1.45% | 0.72x | 14.8 | 2026-12-21T01:52:49.307199+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TON/USD | 0.762 | 41.077 | 22.775 | +0.66% | +0.66% | 4.70x | 26.3 | 2026-12-21T01:52:49.307199+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | CC/USD | 0.07653 | 33.710 | 31.202 | +0.55% | +0.37% | 1.07x | 9.1 | 2026-12-21T01:52:49.307199+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1537 | 32.019 | 27.696 | +0.33% | +0.26% | 1.30x | 13.0 | 2026-12-21T01:52:49.307199+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | MON/USD | 0.00815 | 31.944 | 31.586 | +1.49% | +0.37% | 0.85x | 24.5 | 2026-12-21T01:52:49.307199+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 3.7795 | 27.763 | 29.145 | +0.31% | -0.38% | 1.05x | 14.1 | 2026-12-21T01:52:49.307199+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | DCR/USD | 7.463 | 26.123 | 23.196 | +0.27% | +0.16% | 1.21x | 18.8 | 2026-12-21T01:52:49.307199+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 67.063 | 0.10882 | +0.38% | 0.53x |
| 2 | STRK/USD | 46.958 | 0.05405 | +1.45% | 0.72x |
| 3 | MON/USD | 31.586 | 0.00815 | +0.37% | 0.85x |
| 4 | CC/USD | 31.202 | 0.07653 | +0.37% | 1.07x |
| 5 | PIEVERSE/USD | 29.145 | 3.7795 | -0.38% | 1.05x |
| 6 | PONS/USD | 27.696 | 0.1537 | +0.26% | 1.30x |
| 7 | DCR/USD | 23.196 | 7.463 | +0.16% | 1.21x |
| 8 | TON/USD | 22.775 | 0.762 | +0.66% | 4.70x |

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

- Persisted scans: 4834; predictions: 47521; observations: 2920857.
- Matured sampled outcomes across 1/6/24/48h: 140562; gap abstentions: 46343. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50709477404 · **Generation:** 4834 · **Legacy run:** 50709477404
**Main quote time:** 2026-12-21T01:52:54.273855+00:00 · **Legacy report time:** 2026-12-21T01:53:36.003954+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10882 | 64.21 | +0.38% | 0.53x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 2 | STRK/USD | 0.05405 | 51.42 | +1.45% | 0.72x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | TON/USD ⭐ | 0.762 | 41.08 | +0.66% | 4.70x | STRONG 76/100 | VERY_HIGH 79/100 | Watch |
| 4 | CC/USD ⭐ | 0.07653 | 33.71 | +0.37% | 1.07x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 5 | PONS/USD | 0.1537 | 32.02 | +0.26% | 1.30x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | MON/USD | 0.00815 | 31.94 | +0.37% | 0.85x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 7 | PIEVERSE/USD | 3.7795 | 27.76 | -0.38% | 1.05x | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | DCR/USD ⭐ | 7.463 | 26.12 | +0.16% | 1.21x | WEAK 43/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07653 | 36.23 | +0.37% | 1.07x | 2078 | MODERATE 63/100 | HIGH 67/100 | Watch |
| 2 | TON/USD ⭐ | 0.762 | 28.10 | +0.66% | 4.70x | 1129 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 3 | DCR/USD ⭐ | 7.463 | 23.82 | +0.16% | 1.21x | 2261 | WEAK 37/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** TON/USD, CC/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
