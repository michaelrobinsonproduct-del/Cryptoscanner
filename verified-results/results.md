# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T05:23:03.890554+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52455520976
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 906e60757ee5afbee02a59322756fcff03dfb2cc (atomic ledger/results publication)
**Ledger generation:** 5759 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11096 | 81.744 | 68.182 | +4.08% | -0.29% | 12.86x | 9.9 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 37.754 | 73.453 | 70.553 | +2.83% | +0.16% | 1.21x | 8.5 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZAMA/USD | 0.02958 | 63.350 | 44.768 | +2.21% | +0.72% | 7.32x | 3.4 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ZEC/USD | 826.95 | 63.153 | 61.684 | +1.21% | +0.34% | 0.97x | 3.6 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1581.27 | 60.676 | 58.608 | +0.52% | +0.20% | 1.11x | 0.1 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 49100 | 60.549 | 56.871 | +0.27% | +0.06% | 1.34x | 0.0 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00040979 | 58.359 | 63.718 | +10.22% | -1.76% | 1.34x | 26.2 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5635 | 57.676 | 62.239 | +1.35% | +0.18% | 0.45x | 1.8 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | GRASS/USD | 0.3109 | 57.481 | 64.400 | +5.64% | +0.32% | 0.15x | 12.9 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | NEAR/USD | 2.2411 | 55.834 | 63.843 | +1.58% | -0.04% | 0.22x | 4.5 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRUST/USD | 0.10475 | 52.358 | 65.266 | +10.64% | -1.96% | 0.69x | 29.5 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | WEAK 21/100 | EXTREME 97/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0476883 | 52.305 | 55.279 | +0.49% | +0.31% | 0.55x | 0.2 | 2026-12-29T05:22:57.692656+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 70.553 | 37.754 | +0.16% | 1.21x |
| 2 | ALGO/USD | 68.182 | 0.11096 | -0.29% | 12.86x |
| 3 | TRUST/USD | 65.266 | 0.10475 | -1.96% | 0.69x |
| 4 | GRASS/USD | 64.400 | 0.3109 | +0.32% | 0.15x |
| 5 | NEAR/USD | 63.843 | 2.2411 | -0.04% | 0.22x |
| 6 | AKE/USD | 63.718 | 0.00040979 | -1.76% | 1.34x |
| 7 | SUI/USD | 62.239 | 0.5635 | +0.18% | 0.45x |
| 8 | ZEC/USD | 61.684 | 826.95 | +0.34% | 0.97x |
| 9 | ETH/USD | 58.608 | 1581.27 | +0.20% | 1.11x |
| 10 | XBT/USD | 56.871 | 49100 | +0.06% | 1.34x |
| 11 | XDG/USD | 55.279 | 0.0476883 | +0.31% | 0.55x |
| 12 | ZAMA/USD | 44.768 | 0.02958 | +0.72% | 7.32x |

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

- Persisted scans: 5759; predictions: 55217; observations: 3477815.
- Matured sampled outcomes across 1/6/24/48h: 168219; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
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

**Writer:** 52455520976 · **Generation:** 5759 · **Legacy run:** 52455520976
**Main quote time:** 2026-12-29T05:23:03.890554+00:00 · **Legacy report time:** 2026-12-29T05:23:42.284121+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11096 | 81.74 | -0.29% | 12.86x | STRONG 71/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD ⭐ | 37.754 | 73.45 | +0.16% | 1.21x | STRONG 72/100 | HIGH 62/100 | Watch |
| 3 | ZAMA/USD | 0.02958 | 63.35 | +0.72% | 7.32x | STRONG 87/100 | HIGH 67/100 | Watch |
| 4 | ZEC/USD | 826.95 | 63.15 | +0.34% | 0.97x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD ⭐ | 1581.27 | 60.68 | +0.20% | 1.11x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 49100 | 60.55 | +0.06% | 1.34x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 7 | AKE/USD | 0.00040979 | 58.36 | -1.76% | 1.34x | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | SUI/USD | 0.5635 | 57.68 | +0.18% | 0.45x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | GRASS/USD | 0.3109 | 57.48 | +0.32% | 0.15x | MODERATE 54/100 | EXTREME 88/100 | Do nothing |
| 10 | NEAR/USD | 2.2411 | 55.83 | -0.04% | 0.22x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRUST/USD | 0.10475 | 52.36 | -1.96% | 0.69x | WEAK 21/100 | EXTREME 97/100 | Do nothing |
| 12 | XDG/USD | 0.0476883 | 52.30 | +0.31% | 0.55x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.793 | 73.52 | +0.16% | 1.21x | 14718 | STRONG 72/100 | HIGH 62/100 | Watch |
| 2 | CC/USD | 0.09017 | 67.37 | +0.32% | 3.05x | 10737 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1581.58 | 59.37 | +0.20% | 1.11x | 43436 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
