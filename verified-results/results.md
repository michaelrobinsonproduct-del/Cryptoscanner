# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T20:51:06.059181+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47421658768
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7d27c1d488aed78cfe2161b6e72b6c73f7515a7a (atomic ledger/results publication)
**Ledger generation:** 3042 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02549 | 71.886 | 80.525 | +6.21% | -0.39% | 0.33x | 7.8 | 2026-12-04T20:51:02.331289+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZEC/USD | 962.22 | 62.927 | 62.537 | +2.01% | +0.17% | 0.96x | 13.0 | 2026-12-04T20:51:02.331289+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PAXG/USD | 3760.14 | 60.493 | 62.290 | +1.39% | +0.19% | 0.72x | 1.1 | 2026-12-04T20:51:02.331289+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XAUT/USD | 3761.2 | 55.600 | 55.157 | +1.46% | +0.07% | 1.01x | 0.3 | 2026-12-04T20:51:02.331289+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1362 | 45.641 | 31.010 | +0.89% | -0.07% | 4.80x | 14.7 | 2026-12-04T20:51:02.331289+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | ARB/USD | 0.1214 | 43.975 | 42.347 | +1.17% | -0.17% | 1.25x | 16.5 | 2026-12-04T20:51:02.331289+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | VVV/USD | 22.884 | 34.402 | 44.880 | +0.95% | -1.18% | 0.54x | 24.5 | 2026-12-04T20:51:02.331289+00:00 | Not calibrated | WEAK 12/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | XPL/USD | 0.046 | 27.581 | 32.903 | +0.63% | -0.37% | 0.65x | 8.7 | 2026-12-04T20:51:02.331289+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | KNTQ/USD | 0.21056 | 19.635 | 30.645 | +0.74% | -1.01% | 0.40x | 10.9 | 2026-12-04T20:51:02.331289+00:00 | Not calibrated | WEAK 10/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 80.525 | 0.02549 | -0.39% | 0.33x |
| 2 | ZEC/USD | 62.537 | 962.22 | +0.17% | 0.96x |
| 3 | PAXG/USD | 62.290 | 3760.14 | +0.19% | 0.72x |
| 4 | XAUT/USD | 55.157 | 3761.2 | +0.07% | 1.01x |
| 5 | VVV/USD | 44.880 | 22.884 | -1.18% | 0.54x |
| 6 | ARB/USD | 42.347 | 0.1214 | -0.17% | 1.25x |
| 7 | XPL/USD | 32.903 | 0.046 | -0.37% | 0.65x |
| 8 | WIF/USD | 31.010 | 0.1362 | -0.07% | 4.80x |
| 9 | KNTQ/USD | 30.645 | 0.21056 | -1.01% | 0.40x |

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

- Persisted scans: 3042; predictions: 27674; observations: 1844972.
- Matured sampled outcomes across 1/6/24/48h: 76380; gap abstentions: 30450. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47421658768 · **Generation:** 3042 · **Legacy run:** 47421658768
**Main quote time:** 2026-12-04T20:51:06.059181+00:00 · **Legacy report time:** 2026-12-04T20:51:37.637071+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02549 | 71.89 | -0.39% | 0.33x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZEC/USD | 962.22 | 62.93 | +0.17% | 0.96x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 3 | PAXG/USD | 3760.14 | 60.49 | +0.19% | 0.72x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 4 | XAUT/USD ⭐ | 3761.2 | 55.60 | +0.07% | 1.01x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 5 | WIF/USD | 0.1362 | 45.64 | -0.07% | 4.80x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 6 | ARB/USD | 0.1214 | 43.97 | -0.17% | 1.25x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | VVV/USD | 22.884 | 34.40 | -1.18% | 0.54x | WEAK 12/100 | EXTREME 92/100 | Do nothing |
| 8 | XPL/USD | 0.046 | 27.58 | -0.37% | 0.65x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | KNTQ/USD | 0.21056 | 19.64 | -1.01% | 0.40x | WEAK 10/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3759.4 | 62.66 | +0.07% | 1.01x | 4896 | MODERATE 66/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
