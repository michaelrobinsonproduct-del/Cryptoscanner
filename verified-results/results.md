# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T01:50:18.774784+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48914776787
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 66bdd719b01b3d231fe50a194ca2d4416633c5b9 (atomic ledger/results publication)
**Ledger generation:** 3853 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1318 | 104.829 | 64.829 | +10.29% | +5.69% | 3.72x | 22.8 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | STRONG 95/100 | EXTREME 89/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 720.34 | 73.070 | 58.250 | +0.47% | -0.04% | 3.76x | 0.1 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1455.44 | 72.197 | 58.174 | +0.46% | -0.20% | 3.07x | 0.1 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 47375 | 69.528 | 61.586 | +0.94% | -0.28% | 1.94x | 0.0 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 22.121 | 69.353 | 57.141 | +1.16% | -0.56% | 3.20x | 8.1 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.77805 | 69.087 | 58.388 | +0.51% | +0.04% | 2.05x | 0.4 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0475118 | 65.112 | 51.762 | +0.49% | -0.33% | 3.68x | 0.1 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 57.56 | 59.047 | 57.430 | +0.47% | -0.19% | 1.26x | 1.7 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.742 | 57.118 | 42.987 | +1.09% | -0.17% | 2.81x | 1.7 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 10 | SUI/USD | 0.579 | 45.700 | 55.456 | +0.31% | -0.10% | 0.08x | 3.5 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XMR/USD | 340.68 | 40.053 | 44.722 | +0.76% | +0.09% | 0.49x | 31.2 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.268526 | 39.787 | 45.100 | +0.33% | +0.04% | 0.45x | 0.0 | 2026-12-12T01:50:11.349956+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 64.829 | 0.1318 | +5.69% | 3.72x |
| 2 | XBT/USD | 61.586 | 47375 | -0.28% | 1.94x |
| 3 | XRP/USD | 58.388 | 0.77805 | +0.04% | 2.05x |
| 4 | ZEC/USD | 58.250 | 720.34 | -0.04% | 3.76x |
| 5 | ETH/USD | 58.174 | 1455.44 | -0.20% | 3.07x |
| 6 | SOL/USD | 57.430 | 57.56 | -0.19% | 1.26x |
| 7 | VVV/USD | 57.141 | 22.121 | -0.56% | 3.20x |
| 8 | SUI/USD | 55.456 | 0.579 | -0.10% | 0.08x |
| 9 | XDG/USD | 51.762 | 0.0475118 | -0.33% | 3.68x |
| 10 | TRX/USD | 45.100 | 0.268526 | +0.04% | 0.45x |
| 11 | XMR/USD | 44.722 | 340.68 | +0.09% | 0.49x |
| 12 | AVAX/USD | 42.987 | 5.742 | -0.17% | 2.81x |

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

- Persisted scans: 3853; predictions: 36476; observations: 2331938.
- Matured sampled outcomes across 1/6/24/48h: 105092; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 764 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48914776787 · **Generation:** 3853 · **Legacy run:** 48914776787
**Main quote time:** 2026-12-12T01:50:18.774784+00:00 · **Legacy report time:** 2026-12-12T01:51:04.107928+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1318 | 104.83 | +5.69% | 3.72x | STRONG 100/100 | EXTREME 89/100 | Do nothing |
| 2 | ZEC/USD | 720.34 | 73.07 | -0.04% | 3.76x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1455.44 | 72.20 | -0.20% | 3.07x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 47375 | 69.53 | -0.28% | 1.94x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 22.121 | 69.35 | -0.56% | 3.20x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.77805 | 69.09 | +0.04% | 2.05x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD | 0.0475118 | 65.11 | -0.33% | 3.68x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 57.56 | 59.05 | -0.19% | 1.26x | WEAK 40/100 | HIGH 61/100 | Watch |
| 9 | AVAX/USD | 5.742 | 57.12 | -0.17% | 2.81x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 10 | SUI/USD | 0.579 | 45.70 | -0.10% | 0.08x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XMR/USD | 340.68 | 40.05 | +0.09% | 0.49x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | TRX/USD | 0.268526 | 39.79 | +0.04% | 0.45x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1332 | 86.74 | +5.69% | 3.72x | 3797 | STRONG 100/100 | VERY_HIGH 83/100 | Watch |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
