# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T03:25:26.154636+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49709030801
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5e627616b103ab88d57e49060eca0b7ba1dc8824 (atomic ledger/results publication)
**Ledger generation:** 4330 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 149.7467 | 97.546 | 78.744 | +3.70% | +0.76% | 7.18x | 4.2 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 62.95 | 82.225 | 64.588 | +1.48% | +0.53% | 12.61x | 1.6 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 355.24 | 78.166 | 64.065 | +1.70% | -0.18% | 4.54x | 5.6 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.06149 | 76.555 | 74.146 | +5.73% | +1.10% | 0.69x | 13.0 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1471 | 75.686 | 69.567 | +7.14% | +1.66% | 0.78x | 13.6 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | VVV/USD | 23.881 | 74.986 | 69.206 | +3.75% | +0.48% | 1.34x | 10.5 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 42.14 | 72.225 | 80.186 | +3.77% | -0.05% | 0.23x | 2.4 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ZEC/USD | 626.77 | 68.480 | 63.531 | +1.58% | +0.06% | 1.46x | 5.1 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 9 | INJ/USD | 4.783 | 66.755 | 51.964 | +2.29% | -0.04% | 2.78x | 2.1 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.571 | 65.277 | 49.378 | +1.48% | +0.18% | 3.71x | 1.8 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LINK/USD | 7.04581 | 63.852 | 64.393 | +1.78% | +0.41% | 0.74x | 3.3 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5351 | 62.840 | 61.736 | +1.10% | -0.15% | 1.19x | 1.9 | 2026-12-16T03:25:17.888104+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 80.186 | 42.14 | -0.05% | 0.23x |
| 2 | TAO/USD | 78.744 | 149.7467 | +0.76% | 7.18x |
| 3 | FARTCOIN/USD | 74.146 | 0.06149 | +1.10% | 0.69x |
| 4 | PONS/USD | 69.567 | 0.1471 | +1.66% | 0.78x |
| 5 | VVV/USD | 69.206 | 23.881 | +0.48% | 1.34x |
| 6 | HYPE/USD | 64.588 | 62.95 | +0.53% | 12.61x |
| 7 | LINK/USD | 64.393 | 7.04581 | +0.41% | 0.74x |
| 8 | XMR/USD | 64.065 | 355.24 | -0.18% | 4.54x |
| 9 | ZEC/USD | 63.531 | 626.77 | +0.06% | 1.46x |
| 10 | SUI/USD | 61.736 | 0.5351 | -0.15% | 1.19x |
| 11 | INJ/USD | 51.964 | 4.783 | -0.04% | 2.78x |
| 12 | AVAX/USD | 49.378 | 5.571 | +0.18% | 3.71x |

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

- Persisted scans: 4330; predictions: 41854; observations: 2618109.
- Matured sampled outcomes across 1/6/24/48h: 123395; gap abstentions: 38936. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49709030801 · **Generation:** 4330 · **Legacy run:** 49709030801
**Main quote time:** 2026-12-16T03:25:26.154636+00:00 · **Legacy report time:** 2026-12-16T03:25:53.587334+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 149.7467 | 97.55 | +0.76% | 7.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 62.95 | 82.22 | +0.53% | 12.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD | 355.24 | 78.17 | -0.18% | 4.54x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | FARTCOIN/USD | 0.06149 | 76.55 | +1.10% | 0.69x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 5 | PONS/USD | 0.1471 | 75.69 | +1.66% | 0.78x | MODERATE 63/100 | VERY_HIGH 80/100 | Watch |
| 6 | VVV/USD ⭐ | 23.881 | 74.99 | +0.48% | 1.34x | STRONG 87/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 42.14 | 72.22 | -0.05% | 0.23x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | ZEC/USD | 626.77 | 68.48 | +0.06% | 1.46x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 9 | INJ/USD | 4.783 | 66.75 | -0.04% | 2.78x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 10 | AVAX/USD | 5.571 | 65.28 | +0.18% | 3.71x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | LINK/USD | 7.04581 | 63.85 | +0.41% | 0.74x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5351 | 62.84 | -0.15% | 1.19x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 149.7467 | 95.93 | +0.76% | 7.18x | 8060 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZBCN/USD | 0.001495 | 82.46 | +1.98% | 2.19x | 6302 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 3 | VVV/USD ⭐ | 23.881 | 80.71 | +0.48% | 1.34x | 9117 | STRONG 90/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD ⭐ | 63.03 | 77.75 | +0.53% | 12.61x | 17970 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | OP/USD | 0.06295 | 76.08 | +0.93% | 1.49x | 1956 | STRONG 83/100 | HIGH 60/100 | Watch |
| 6 | TRUMP/USD | 0.7926 | 72.06 | +0.11% | 1.04x | 4109 | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TAO/USD, HYPE/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
