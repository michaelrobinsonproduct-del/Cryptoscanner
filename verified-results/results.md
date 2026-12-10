# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T14:59:51.266170+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48573576679
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6435ac52d8aaa0d73d8ca3e100de05ecd8779422 (atomic ledger/results publication)
**Ledger generation:** 3690 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.0929 | 84.212 | 83.522 | +6.90% | +0.22% | 0.96x | 10.8 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 2 | VVV/USD | 26.019 | 81.942 | 83.741 | +4.68% | -0.05% | 0.84x | 8.1 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 3 | CAP/USD | 0.100923 | 77.931 | 90.964 | +8.36% | -3.40% | 1.40x | 0.1 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | MODERATE 59/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | APE/USD | 0.05444 | 70.058 | 67.537 | +11.92% | +0.49% | 1.01x | 18.4 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | BLESS/USD | 0.01764 | 63.003 | 67.488 | +7.38% | -0.36% | 0.73x | 40.2 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | WEAK 22/100 | EXTREME 98/100 | Do nothing | WATCH |
| 6 | GRASS/USD | 0.2939 | 60.633 | 49.549 | +3.78% | +0.80% | 1.71x | 20.4 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | AAVE/USD | 93.92 | 51.483 | 53.179 | +1.36% | -0.07% | 0.87x | 7.4 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | TIA/USD | 0.2502 | 47.867 | 33.464 | +0.89% | -0.12% | 3.45x | 8.0 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5409 | 46.412 | 45.468 | +0.45% | +0.17% | 1.01x | 5.6 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | MORPHO/USD | 1.30665 | 42.724 | 40.151 | +1.87% | -0.01% | 1.26x | 9.4 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | WEAK 31/100 | HIGH 66/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07085 | 40.533 | 38.661 | +0.97% | +0.51% | 0.93x | 8.5 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XDC/USD | 0.02402 | 37.017 | 27.563 | +0.38% | -1.11% | 13.61x | 16.7 | 2026-12-10T14:59:42.886025+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 90.964 | 0.100923 | -3.40% | 1.40x |
| 2 | VVV/USD | 83.741 | 26.019 | -0.05% | 0.84x |
| 3 | FET/USD | 83.522 | 0.0929 | +0.22% | 0.96x |
| 4 | APE/USD | 67.537 | 0.05444 | +0.49% | 1.01x |
| 5 | BLESS/USD | 67.488 | 0.01764 | -0.36% | 0.73x |
| 6 | AAVE/USD | 53.179 | 93.92 | -0.07% | 0.87x |
| 7 | GRASS/USD | 49.549 | 0.2939 | +0.80% | 1.71x |
| 8 | DOT/USD | 45.468 | 0.5409 | +0.17% | 1.01x |
| 9 | MORPHO/USD | 40.151 | 1.30665 | -0.01% | 1.26x |
| 10 | CC/USD | 38.661 | 0.07085 | +0.51% | 0.93x |
| 11 | TIA/USD | 33.464 | 0.2502 | -0.12% | 3.45x |
| 12 | XDC/USD | 27.563 | 0.02402 | -1.11% | 13.61x |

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

- Persisted scans: 3690; predictions: 34666; observations: 2234820.
- Matured sampled outcomes across 1/6/24/48h: 97776; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48573576679 · **Generation:** 3690 · **Legacy run:** 48573576679
**Main quote time:** 2026-12-10T14:59:51.266170+00:00 · **Legacy report time:** 2026-12-10T15:00:32.482091+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0929 | 84.21 | +0.22% | 0.96x | STRONG 77/100 | HIGH 68/100 | Watch |
| 2 | VVV/USD | 26.019 | 81.94 | -0.05% | 0.84x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 3 | CAP/USD ⭐ | 0.100923 | 77.93 | -3.40% | 1.40x | MODERATE 69/100 | HIGH 65/100 | Do nothing |
| 4 | APE/USD ⭐ | 0.05444 | 70.06 | +0.49% | 1.01x | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 5 | BLESS/USD | 0.01764 | 63.00 | -0.36% | 0.73x | WEAK 22/100 | EXTREME 98/100 | Do nothing |
| 6 | GRASS/USD ⭐ | 0.2939 | 60.63 | +0.80% | 1.71x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 7 | AAVE/USD | 93.92 | 51.48 | -0.07% | 0.87x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 8 | TIA/USD | 0.2502 | 47.87 | -0.12% | 3.45x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 9 | DOT/USD | 0.5409 | 46.41 | +0.17% | 1.01x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | MORPHO/USD | 1.30665 | 42.72 | -0.01% | 1.26x | WEAK 31/100 | HIGH 66/100 | Do nothing |
| 11 | CC/USD ⭐ | 0.07085 | 40.53 | +0.51% | 0.93x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 12 | XDC/USD | 0.02402 | 37.02 | -1.11% | 13.61x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.100396 | 81.82 | +0.73% | 1.01x | 18200 | STRONG 71/100 | VERY_HIGH 74/100 | Watch |
| 2 | FET/USD ⭐ | 0.0931 | 81.65 | +0.54% | 1.41x | 6811 | STRONG 86/100 | HIGH 67/100 | Watch |
| 3 | APE/USD ⭐ | 0.05496 | 77.94 | +1.61% | 1.52x | 5580 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 4 | GRASS/USD ⭐ | 0.2939 | 70.92 | +1.27% | 3.35x | 1412 | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 5 | CC/USD ⭐ | 0.07075 | 41.08 | +0.80% | 1.78x | 4818 | STRONG 76/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** FET/USD, CAP/USD, APE/USD, GRASS/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
