# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T20:38:31.836053+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51163241350
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7b79c465a41c43180a854dc53017f2d47cb1ecff (atomic ledger/results publication)
**Ledger generation:** 5064 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15753 | 121.599 | 92.067 | +6.67% | +2.91% | 5.61x | 15.9 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 46368.7 | 101.059 | 76.165 | +3.05% | +1.98% | 5.16x | 0.3 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0494903 | 99.131 | 71.755 | +3.77% | +2.48% | 5.72x | 1.8 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.10653 | 93.334 | 92.960 | +10.52% | -1.10% | 1.59x | 14.1 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 5 | OP/USD | 0.06162 | 93.085 | 66.121 | +5.51% | +2.39% | 4.52x | 6.5 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 66.84 | 88.504 | 70.694 | +2.56% | +1.13% | 2.21x | 4.5 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ANTS/USD | 0.3338 | 84.569 | 71.331 | +9.16% | -0.35% | 2.52x | 9.0 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | ETH/USD | 1503.25 | 84.550 | 62.370 | +1.18% | +1.44% | 2.82x | 1.7 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XRP/USD | 0.76081 | 83.436 | 60.880 | +0.95% | +1.51% | 6.85x | 1.6 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | STRK/USD | 0.05266 | 81.117 | 68.606 | +8.15% | -0.50% | 8.14x | 32.7 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | MON/USD | 0.00796 | 80.791 | 67.545 | +7.13% | +2.40% | 1.12x | 25.2 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | LTC/USD | 42.56 | 79.431 | 65.253 | +2.16% | +1.36% | 1.74x | 2.3 | 2026-12-22T20:38:25.352485+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.960 | 0.10653 | -1.10% | 1.59x |
| 2 | ONDO/USD | 92.067 | 0.15753 | +2.91% | 5.61x |
| 3 | XBT/USD | 76.165 | 46368.7 | +1.98% | 5.16x |
| 4 | XDG/USD | 71.755 | 0.0494903 | +2.48% | 5.72x |
| 5 | ANTS/USD | 71.331 | 0.3338 | -0.35% | 2.52x |
| 6 | HYPE/USD | 70.694 | 66.84 | +1.13% | 2.21x |
| 7 | STRK/USD | 68.606 | 0.05266 | -0.50% | 8.14x |
| 8 | MON/USD | 67.545 | 0.00796 | +2.40% | 1.12x |
| 9 | OP/USD | 66.121 | 0.06162 | +2.39% | 4.52x |
| 10 | LTC/USD | 65.253 | 42.56 | +1.36% | 1.74x |
| 11 | ETH/USD | 62.370 | 1503.25 | +1.44% | 2.82x |
| 12 | XRP/USD | 60.880 | 0.76081 | +1.51% | 6.85x |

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

- Persisted scans: 5064; predictions: 49393; observations: 3058834.
- Matured sampled outcomes across 1/6/24/48h: 144347; gap abstentions: 49236. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51163241350 · **Generation:** 5064 · **Legacy run:** 51163241350
**Main quote time:** 2026-12-22T20:38:31.836053+00:00 · **Legacy report time:** 2026-12-22T20:39:16.810412+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15753 | 121.60 | +2.91% | 5.61x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 46368.7 | 101.06 | +1.98% | 5.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0494903 | 99.13 | +2.48% | 5.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ALGO/USD | 0.10653 | 93.33 | -1.10% | 1.59x | MODERATE 62/100 | VERY_HIGH 71/100 | Watch |
| 5 | OP/USD | 0.06162 | 93.09 | +2.39% | 4.52x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 66.84 | 88.50 | +1.13% | 2.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ANTS/USD | 0.3338 | 84.57 | -0.35% | 2.52x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 8 | ETH/USD | 1503.25 | 84.55 | +1.44% | 2.82x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 9 | XRP/USD | 0.76081 | 83.44 | +1.51% | 6.85x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 10 | STRK/USD | 0.05266 | 81.12 | -0.50% | 8.14x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 11 | MON/USD ⭐ | 0.00796 | 80.79 | +2.40% | 1.12x | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 12 | LTC/USD ⭐ | 42.56 | 79.43 | +1.36% | 1.74x | STRONG 95/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15742 | 100.00 | +2.91% | 5.61x | 22418 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 46391.7 | 100.00 | +1.98% | 5.16x | 157401 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.049512 | 100.00 | +2.48% | 5.72x | 6277 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD | 4.024e-06 | 88.64 | +2.87% | 7.21x | 3566 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 66.94 | 80.92 | +1.13% | 2.21x | 10308 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | MON/USD ⭐ | 0.00797 | 80.78 | +2.40% | 1.12x | 3278 | STRONG 80/100 | VERY_HIGH 73/100 | Watch |
| 7 | PEARL/USD | 1.4538 | 79.52 | +1.67% | 3.17x | 7745 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | VVV/USD | 29.901 | 77.59 | +2.00% | 2.35x | 6464 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 9 | CC/USD | 0.08291 | 75.79 | +1.70% | 1.30x | 9345 | MODERATE 68/100 | HIGH 61/100 | Watch |
| 10 | LTC/USD ⭐ | 42.59 | 74.22 | +1.36% | 1.74x | 12311 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ONDO/USD, XBT/USD, XDG/USD, HYPE/USD, MON/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
