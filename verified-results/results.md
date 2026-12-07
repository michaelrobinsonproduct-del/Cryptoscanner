# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T19:03:27.065707+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47897102606
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 99f2c1111f09e25b7d3e52b2a3ebba22951426c4 (atomic ledger/results publication)
**Ledger generation:** 3427 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 318.89 | 85.409 | 95.134 | +6.93% | -1.24% | 0.65x | 9.7 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | A/USD | 0.05569 | 78.183 | 66.570 | +7.12% | -0.68% | 30.75x | 19.8 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.8251 | 74.685 | 70.507 | +10.15% | +0.32% | 1.26x | 24.1 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 4 | VVV/USD | 24.78 | 74.541 | 86.927 | +5.60% | -0.90% | 0.21x | 6.5 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.631e-06 | 65.483 | 76.585 | +3.48% | -0.66% | 0.22x | 5.5 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XPL/USD | 0.02532 | 65.161 | 71.827 | +8.11% | +0.12% | 0.27x | 15.8 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78987 | 64.037 | 73.557 | +2.69% | -0.29% | 0.19x | 0.5 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 47515.8 | 62.101 | 70.948 | +2.44% | -0.86% | 0.54x | 2.2 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XLM/USD | 0.122304 | 60.254 | 63.545 | +2.21% | -0.20% | 0.77x | 5.1 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1455.02 | 57.827 | 66.865 | +1.70% | -0.80% | 0.50x | 0.1 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BCH/USD | 186.95 | 53.779 | 64.641 | +3.64% | -0.27% | 0.05x | 6.4 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.266293 | 52.125 | 60.706 | +0.94% | -0.12% | 0.20x | 1.8 | 2026-12-07T19:03:18.778638+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.134 | 318.89 | -1.24% | 0.65x |
| 2 | VVV/USD | 86.927 | 24.78 | -0.90% | 0.21x |
| 3 | PEPE/USD | 76.585 | 3.631e-06 | -0.66% | 0.22x |
| 4 | XRP/USD | 73.557 | 0.78987 | -0.29% | 0.19x |
| 5 | XPL/USD | 71.827 | 0.02532 | +0.12% | 0.27x |
| 6 | XBT/USD | 70.948 | 47515.8 | -0.86% | 0.54x |
| 7 | PIEVERSE/USD | 70.507 | 3.8251 | +0.32% | 1.26x |
| 8 | ETH/USD | 66.865 | 1455.02 | -0.80% | 0.50x |
| 9 | A/USD | 66.570 | 0.05569 | -0.68% | 30.75x |
| 10 | BCH/USD | 64.641 | 186.95 | -0.27% | 0.05x |
| 11 | XLM/USD | 63.545 | 0.122304 | -0.20% | 0.77x |
| 12 | TRX/USD | 60.706 | 0.266293 | -0.12% | 0.20x |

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

- Persisted scans: 3427; predictions: 32048; observations: 2078430.
- Matured sampled outcomes across 1/6/24/48h: 91531; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 628 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47897102606 · **Generation:** 3427 · **Legacy run:** 47897102606
**Main quote time:** 2026-12-07T19:03:27.065707+00:00 · **Legacy report time:** 2026-12-07T19:04:00.773728+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 318.89 | 85.41 | -1.24% | 0.65x | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | A/USD | 0.05569 | 78.18 | -0.68% | 30.75x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.8251 | 74.69 | +0.32% | 1.26x | STRONG 72/100 | HIGH 67/100 | Watch |
| 4 | VVV/USD | 24.78 | 74.54 | -0.90% | 0.21x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 5 | PEPE/USD | 3.631e-06 | 65.48 | -0.66% | 0.22x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 6 | XPL/USD | 0.02532 | 65.16 | +0.12% | 0.27x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 7 | XRP/USD | 0.78987 | 64.04 | -0.29% | 0.19x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 47515.8 | 62.10 | -0.86% | 0.54x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | XLM/USD | 0.122304 | 60.25 | -0.20% | 0.77x | WEAK 35/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1455.02 | 57.83 | -0.80% | 0.50x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BCH/USD | 186.95 | 53.78 | -0.27% | 0.05x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.266293 | 52.12 | -0.12% | 0.20x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.8251 | 76.53 | +0.32% | 1.26x | 3625 | STRONG 73/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
