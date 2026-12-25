# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T18:25:49.237602+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51827558604
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce0c87b0451826583b2d815db8fd423787d21bdd (atomic ledger/results publication)
**Ledger generation:** 5400 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 396.71 | 90.079 | 73.200 | +3.27% | +1.21% | 2.08x | 9.3 | 2026-12-25T18:25:41.535609+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DGAI/USD | 0.71108 | 83.674 | 83.705 | +8.03% | -0.13% | 1.06x | 10.4 | 2026-12-25T18:25:41.535609+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | ETH/USD | 1576.26 | 76.597 | 61.444 | +1.02% | +0.30% | 2.36x | 1.3 | 2026-12-25T18:25:41.535609+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.81425 | 75.409 | 57.984 | +0.47% | +0.49% | 8.01x | 0.6 | 2026-12-25T18:25:41.535609+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 49490.1 | 70.373 | 59.361 | +0.62% | +0.22% | 1.99x | 0.0 | 2026-12-25T18:25:41.535609+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | CC/USD | 0.08589 | 68.726 | 66.963 | +4.11% | +0.15% | 1.10x | 1.2 | 2026-12-25T18:25:41.535609+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03788 | 65.478 | 67.034 | +4.32% | +0.26% | 0.71x | 2.6 | 2026-12-25T18:25:41.535609+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BNB/USD | 466.07 | 38.157 | 38.341 | +0.58% | +0.18% | 0.89x | 1.9 | 2026-12-25T18:25:41.535609+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4546 | 25.451 | 30.885 | +0.63% | +0.10% | 0.41x | 20.0 | 2026-12-25T18:25:41.535609+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 83.705 | 0.71108 | -0.13% | 1.06x |
| 2 | XMR/USD | 73.200 | 396.71 | +1.21% | 2.08x |
| 3 | NIGHT/USD | 67.034 | 0.03788 | +0.26% | 0.71x |
| 4 | CC/USD | 66.963 | 0.08589 | +0.15% | 1.10x |
| 5 | ETH/USD | 61.444 | 1576.26 | +0.30% | 2.36x |
| 6 | XBT/USD | 59.361 | 49490.1 | +0.22% | 1.99x |
| 7 | XRP/USD | 57.984 | 0.81425 | +0.49% | 8.01x |
| 8 | BNB/USD | 38.341 | 466.07 | +0.18% | 0.89x |
| 9 | PEARL/USD | 30.885 | 1.4546 | +0.10% | 0.41x |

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

- Persisted scans: 5400; predictions: 52478; observations: 3261010.
- Matured sampled outcomes across 1/6/24/48h: 156466; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51827558604 · **Generation:** 5400 · **Legacy run:** 51827558604
**Main quote time:** 2026-12-25T18:25:49.237602+00:00 · **Legacy report time:** 2026-12-25T18:26:20.910485+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 396.71 | 90.08 | +1.21% | 2.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD | 0.71108 | 83.67 | -0.13% | 1.06x | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 3 | ETH/USD ⭐ | 1576.26 | 76.60 | +0.30% | 2.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.81425 | 75.41 | +0.49% | 8.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 49490.1 | 70.37 | +0.22% | 1.99x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 6 | CC/USD ⭐ | 0.08589 | 68.73 | +0.15% | 1.10x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 7 | NIGHT/USD | 0.03788 | 65.48 | +0.26% | 0.71x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | BNB/USD | 466.07 | 38.16 | +0.18% | 0.89x | WEAK 39/100 | HIGH 67/100 | Watch |
| 9 | PEARL/USD | 1.4546 | 25.45 | +0.10% | 0.41x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0859 | 88.79 | +0.15% | 1.10x | 8183 | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD ⭐ | 395.67 | 80.92 | +1.21% | 2.08x | 10804 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1576.77 | 69.30 | +0.30% | 2.36x | 47474 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.81403 | 66.28 | +0.49% | 8.01x | 28228 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 49491 | 64.10 | +0.22% | 1.99x | 164723 | STRONG 87/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, ETH/USD, XRP/USD, XBT/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
