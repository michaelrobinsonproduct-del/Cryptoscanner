# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T15:24:48.268420+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48334853375
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e489a3c1f211f8621bf9f960ebaea257a1a17611 (atomic ledger/results publication)
**Ledger generation:** 3558 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.99 | 111.404 | 98.437 | +7.87% | -0.41% | 2.80x | 3.1 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1528.47 | 99.710 | 99.084 | +7.01% | -0.29% | 1.21x | 1.8 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 50682.8 | 99.332 | 98.836 | +7.17% | -0.06% | 1.08x | 2.3 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0505551 | 96.671 | 83.996 | +4.18% | -0.47% | 4.01x | 0.6 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.82827 | 90.766 | 90.055 | +5.04% | -0.54% | 1.34x | 0.5 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 62.57 | 87.395 | 88.099 | +4.84% | -0.62% | 1.24x | 1.6 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 7 | BNB/USD | 465.31 | 81.753 | 66.667 | +4.34% | +0.02% | 3.01x | 2.6 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 7.62176 | 80.219 | 85.609 | +4.90% | -0.30% | 0.61x | 7.3 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | CC/USD | 0.07299 | 75.599 | 76.862 | +7.58% | +0.10% | 0.83x | 6.9 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 10 | AAVE/USD | 93.62 | 75.082 | 83.614 | +5.77% | -0.06% | 0.18x | 4.3 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PAXG/USD | 3776 | 72.380 | 55.815 | +1.26% | +0.31% | 125.01x | 1.4 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | LTC/USD | 36.28 | 71.342 | 80.468 | +3.84% | -0.80% | 0.49x | 2.8 | 2026-12-09T15:24:41.714363+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.084 | 1528.47 | -0.29% | 1.21x |
| 2 | XBT/USD | 98.836 | 50682.8 | -0.06% | 1.08x |
| 3 | HYPE/USD | 98.437 | 63.99 | -0.41% | 2.80x |
| 4 | XRP/USD | 90.055 | 0.82827 | -0.54% | 1.34x |
| 5 | SOL/USD | 88.099 | 62.57 | -0.62% | 1.24x |
| 6 | LINK/USD | 85.609 | 7.62176 | -0.30% | 0.61x |
| 7 | XDG/USD | 83.996 | 0.0505551 | -0.47% | 4.01x |
| 8 | AAVE/USD | 83.614 | 93.62 | -0.06% | 0.18x |
| 9 | LTC/USD | 80.468 | 36.28 | -0.80% | 0.49x |
| 10 | CC/USD | 76.862 | 0.07299 | +0.10% | 0.83x |
| 11 | BNB/USD | 66.667 | 465.31 | +0.02% | 3.01x |
| 12 | PAXG/USD | 55.815 | 3776 | +0.31% | 125.01x |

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

- Persisted scans: 3558; predictions: 33424; observations: 2156261.
- Matured sampled outcomes across 1/6/24/48h: 93907; gap abstentions: 36205. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48334853375 · **Generation:** 3558 · **Legacy run:** 48334853375
**Main quote time:** 2026-12-09T15:24:48.268420+00:00 · **Legacy report time:** 2026-12-09T15:25:22.939577+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.99 | 111.40 | -0.41% | 2.80x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1528.47 | 99.71 | -0.29% | 1.21x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 50682.8 | 99.33 | -0.06% | 1.08x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 4 | XDG/USD | 0.0505551 | 96.67 | -0.47% | 4.01x | STRONG 78/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.82827 | 90.77 | -0.54% | 1.34x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 62.57 | 87.40 | -0.62% | 1.24x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 7 | BNB/USD ⭐ | 465.31 | 81.75 | +0.02% | 3.01x | STRONG 96/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 7.62176 | 80.22 | -0.30% | 0.61x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 9 | CC/USD | 0.07299 | 75.60 | +0.10% | 0.83x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 10 | AAVE/USD | 93.62 | 75.08 | -0.06% | 0.18x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | PAXG/USD | 3776 | 72.38 | +0.31% | 125.01x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 12 | LTC/USD | 36.28 | 71.34 | -0.80% | 0.49x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BNB/USD ⭐ | 465.31 | 89.30 | +0.12% | 3.17x | 3947 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
