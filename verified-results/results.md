# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T22:51:51.170205+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50549537346
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 90137fcbb46460c67081800275c4ff6c04cb1b14 (atomic ledger/results publication)
**Ledger generation:** 4724 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 382.48 | 106.282 | 97.384 | +6.85% | +0.80% | 1.49x | 5.2 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TAO/USD | 179.4851 | 97.205 | 95.857 | +9.29% | +0.15% | 1.06x | 8.3 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 3 | LTC/USD | 44.11 | 90.387 | 91.770 | +5.58% | +0.00% | 0.86x | 4.5 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03871 | 85.079 | 88.102 | +7.89% | -0.18% | 0.79x | 2.6 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 60.21 | 82.086 | 84.746 | +4.37% | +0.05% | 0.71x | 1.7 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEPE/USD | 4.156e-06 | 80.581 | 86.512 | +4.98% | +0.10% | 0.36x | 4.8 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.050178 | 79.631 | 80.333 | +4.78% | +0.12% | 0.87x | 1.3 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 47169.3 | 73.877 | 77.493 | +3.21% | +0.02% | 0.63x | 0.0 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.611 | 72.710 | 77.542 | +3.45% | +0.03% | 0.50x | 3.3 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79481 | 72.582 | 77.193 | +3.22% | +0.13% | 0.48x | 0.6 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ETH/USD | 1561.08 | 69.445 | 76.450 | +3.07% | -0.01% | 0.30x | 0.1 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ZEC/USD | 680.42 | 53.711 | 60.169 | +0.82% | -0.23% | 0.47x | 1.2 | 2026-12-19T22:51:43.881937+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 97.384 | 382.48 | +0.80% | 1.49x |
| 2 | TAO/USD | 95.857 | 179.4851 | +0.15% | 1.06x |
| 3 | LTC/USD | 91.770 | 44.11 | +0.00% | 0.86x |
| 4 | NIGHT/USD | 88.102 | 0.03871 | -0.18% | 0.79x |
| 5 | PEPE/USD | 86.512 | 4.156e-06 | +0.10% | 0.36x |
| 6 | SOL/USD | 84.746 | 60.21 | +0.05% | 0.71x |
| 7 | XDG/USD | 80.333 | 0.050178 | +0.12% | 0.87x |
| 8 | SUI/USD | 77.542 | 0.611 | +0.03% | 0.50x |
| 9 | XBT/USD | 77.493 | 47169.3 | +0.02% | 0.63x |
| 10 | XRP/USD | 77.193 | 0.79481 | +0.13% | 0.48x |
| 11 | ETH/USD | 76.450 | 1561.08 | -0.01% | 0.30x |
| 12 | ZEC/USD | 60.169 | 680.42 | -0.23% | 0.47x |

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

- Persisted scans: 4724; predictions: 46552; observations: 2854559.
- Matured sampled outcomes across 1/6/24/48h: 137146; gap abstentions: 45038. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50549537346 · **Generation:** 4724 · **Legacy run:** 50549537346
**Main quote time:** 2026-12-19T22:51:51.170205+00:00 · **Legacy report time:** 2026-12-19T22:52:18.748291+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 382.48 | 106.28 | +0.80% | 1.49x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 179.4851 | 97.21 | +0.15% | 1.06x | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD | 44.11 | 90.39 | +0.00% | 0.86x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | NIGHT/USD | 0.03871 | 85.08 | -0.18% | 0.79x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD | 60.21 | 82.09 | +0.05% | 0.71x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEPE/USD | 4.156e-06 | 80.58 | +0.10% | 0.36x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD | 0.050178 | 79.63 | +0.12% | 0.87x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD | 47169.3 | 73.88 | +0.02% | 0.63x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.611 | 72.71 | +0.03% | 0.50x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.79481 | 72.58 | +0.13% | 0.48x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | ETH/USD | 1561.08 | 69.45 | -0.01% | 0.30x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | ZEC/USD | 680.42 | 53.71 | -0.23% | 0.47x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 382.46 | 92.86 | +0.80% | 1.49x | 11505 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 179.4851 | 89.26 | +0.15% | 1.06x | 14160 | STRONG 80/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
