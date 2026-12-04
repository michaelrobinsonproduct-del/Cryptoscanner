# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T19:45:21.423087+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47410584219
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a996afb8dc5aa0c44bdc8db64be6218c1556065d (atomic ledger/results publication)
**Ledger generation:** 3036 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02569 | 94.706 | 80.289 | +7.04% | -0.12% | 15.10x | 11.7 | 2026-12-04T19:45:16.663978+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 23.177 | 69.017 | 62.929 | +2.25% | +0.36% | 1.43x | 10.4 | 2026-12-04T19:45:16.663978+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PAXG/USD | 3756.11 | 52.764 | 59.223 | +1.28% | +0.01% | 0.35x | 1.2 | 2026-12-04T19:45:16.663978+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 946.17 | 52.404 | 54.170 | +0.30% | +0.55% | 0.55x | 5.9 | 2026-12-04T19:45:16.663978+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | STABLE/USD | 0.02262 | 48.297 | 45.936 | +4.48% | +0.00% | 1.24x | 35.4 | 2026-12-04T19:45:16.663978+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | XAUT/USD | 3758.1 | 47.698 | 53.667 | +1.37% | -0.09% | 0.45x | 0.5 | 2026-12-04T19:45:16.663978+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ARB/USD | 0.1216 | 40.136 | 47.826 | +1.33% | -0.73% | 0.60x | 8.2 | 2026-12-04T19:45:16.663978+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | WIF/USD | 0.136 | 23.991 | 26.252 | +0.74% | -0.66% | 1.10x | 22.0 | 2026-12-04T19:45:16.663978+00:00 | Not calibrated | WEAK 12/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 80.289 | 0.02569 | -0.12% | 15.10x |
| 2 | VVV/USD | 62.929 | 23.177 | +0.36% | 1.43x |
| 3 | PAXG/USD | 59.223 | 3756.11 | +0.01% | 0.35x |
| 4 | ZEC/USD | 54.170 | 946.17 | +0.55% | 0.55x |
| 5 | XAUT/USD | 53.667 | 3758.1 | -0.09% | 0.45x |
| 6 | ARB/USD | 47.826 | 0.1216 | -0.73% | 0.60x |
| 7 | STABLE/USD | 45.936 | 0.02262 | +0.00% | 1.24x |
| 8 | WIF/USD | 26.252 | 0.136 | -0.66% | 1.10x |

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

- Persisted scans: 3036; predictions: 27632; observations: 1841366.
- Matured sampled outcomes across 1/6/24/48h: 76227; gap abstentions: 30390. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47410584219 · **Generation:** 3036 · **Legacy run:** 47410584219
**Main quote time:** 2026-12-04T19:45:21.423087+00:00 · **Legacy report time:** 2026-12-04T19:45:48.651889+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02569 | 94.71 | -0.12% | 15.10x | STRONG 72/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD ⭐ | 23.177 | 69.02 | +0.36% | 1.43x | STRONG 85/100 | HIGH 61/100 | Watch |
| 3 | PAXG/USD | 3756.11 | 52.76 | +0.01% | 0.35x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 946.17 | 52.40 | +0.55% | 0.55x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | STABLE/USD | 0.02262 | 48.30 | +0.00% | 1.24x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | XAUT/USD | 3758.1 | 47.70 | -0.09% | 0.45x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ARB/USD | 0.1216 | 40.14 | -0.73% | 0.60x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | WIF/USD | 0.136 | 23.99 | -0.66% | 1.10x | WEAK 12/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.149 | 63.67 | +0.36% | 1.43x | 10217 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
