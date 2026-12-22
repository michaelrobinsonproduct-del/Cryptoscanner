# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T20:19:37.265724+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51159014869
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2c4df0d7bf7064d06cd01f44036cc83480d7ed42 (atomic ledger/results publication)
**Ledger generation:** 5062 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15345 | 96.950 | 74.940 | +3.91% | +1.40% | 9.51x | 14.3 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.0079 | 90.007 | 72.648 | +6.33% | +1.78% | 1.85x | 12.6 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 66.12 | 84.400 | 64.448 | +1.46% | +0.99% | 7.09x | 1.5 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.0515 | 71.690 | 67.660 | +5.77% | +0.33% | 1.24x | 23.3 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | LTC/USD | 42.01 | 71.271 | 55.319 | +0.84% | +0.19% | 2.61x | 2.4 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0482291 | 66.475 | 51.486 | +1.12% | -0.00% | 4.57x | 3.4 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.08125 | 62.430 | 50.700 | +1.23% | -0.27% | 2.31x | 1.2 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 45409.4 | 61.497 | 61.392 | +0.91% | +0.00% | 1.01x | 0.0 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ANTS/USD | 0.3392 | 60.244 | 71.335 | +10.92% | -1.62% | 0.70x | 8.8 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | WEAK 35/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.279135 | 58.260 | 51.331 | +0.61% | -0.01% | 1.70x | 0.4 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 11 | OP/USD | 0.06028 | 57.396 | 50.159 | +3.22% | -0.07% | 1.76x | 6.7 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.434 | 43.800 | 41.057 | +1.05% | +0.16% | 1.19x | 6.3 | 2026-12-22T20:19:29.495427+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 74.940 | 0.15345 | +1.40% | 9.51x |
| 2 | MON/USD | 72.648 | 0.0079 | +1.78% | 1.85x |
| 3 | ANTS/USD | 71.335 | 0.3392 | -1.62% | 0.70x |
| 4 | STRK/USD | 67.660 | 0.0515 | +0.33% | 1.24x |
| 5 | HYPE/USD | 64.448 | 66.12 | +0.99% | 7.09x |
| 6 | XBT/USD | 61.392 | 45409.4 | +0.00% | 1.01x |
| 7 | LTC/USD | 55.319 | 42.01 | +0.19% | 2.61x |
| 8 | XDG/USD | 51.486 | 0.0482291 | -0.00% | 4.57x |
| 9 | TRX/USD | 51.331 | 0.279135 | -0.01% | 1.70x |
| 10 | CC/USD | 50.700 | 0.08125 | -0.27% | 2.31x |
| 11 | OP/USD | 50.159 | 0.06028 | -0.07% | 1.76x |
| 12 | PEARL/USD | 41.057 | 1.434 | +0.16% | 1.19x |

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

- Persisted scans: 5062; predictions: 49369; observations: 3057642.
- Matured sampled outcomes across 1/6/24/48h: 144286; gap abstentions: 49212. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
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

**Writer:** 51159014869 · **Generation:** 5062 · **Legacy run:** 51159014869
**Main quote time:** 2026-12-22T20:19:37.265724+00:00 · **Legacy report time:** 2026-12-22T20:20:12.226873+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15345 | 96.95 | +1.40% | 9.51x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.0079 | 90.01 | +1.78% | 1.85x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 66.12 | 84.40 | +0.99% | 7.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD ⭐ | 0.0515 | 71.69 | +0.33% | 1.24x | STRONG 71/100 | VERY_HIGH 74/100 | Watch |
| 5 | LTC/USD | 42.01 | 71.27 | +0.19% | 2.61x | STRONG 81/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0482291 | 66.48 | -0.00% | 4.57x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.08125 | 62.43 | -0.27% | 2.31x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 45409.4 | 61.50 | +0.00% | 1.01x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | ANTS/USD | 0.3392 | 60.24 | -1.62% | 0.70x | WEAK 35/100 | EXTREME 92/100 | Do nothing |
| 10 | TRX/USD | 0.279135 | 58.26 | -0.01% | 1.70x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 11 | OP/USD | 0.06028 | 57.40 | -0.07% | 1.76x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 12 | PEARL/USD | 1.434 | 43.80 | +0.16% | 1.19x | MODERATE 47/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 688.96 | 100.00 | +2.80% | 95.96x | 31701 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.05216 | 91.53 | +7.49% | 5.66x | 5073 | STRONG 96/100 | EXTREME 87/100 | Do nothing |
| 3 | MON/USD ⭐ | 0.00792 | 75.98 | +0.51% | 1.41x | 3025 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 4 | HYPE/USD ⭐ | 66.31 | 75.60 | +0.21% | 7.13x | 10226 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** MON/USD, HYPE/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
