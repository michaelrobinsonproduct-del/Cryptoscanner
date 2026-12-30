# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T03:29:17.369336+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52670677897
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 54ffa5bc5cb81cb29dce9fa804f3c03537c73596 (atomic ledger/results publication)
**Ledger generation:** 5889 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06358 | 80.153 | 83.160 | +8.35% | +0.92% | 0.24x | 17.3 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | CC/USD | 0.09309 | 75.984 | 76.262 | +3.92% | -0.67% | 1.31x | 6.4 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 180.2057 | 71.385 | 61.194 | +1.73% | -0.64% | 2.34x | 11.9 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 4 | VVV/USD | 36.337 | 71.166 | 64.266 | +1.92% | +0.52% | 1.43x | 8.3 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003401 | 69.909 | 67.555 | +3.78% | +0.59% | 0.94x | 5.9 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1544.38 | 64.468 | 58.149 | +0.53% | +0.00% | 1.63x | 1.2 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04202 | 61.653 | 62.147 | +2.96% | +0.12% | 0.89x | 7.1 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 8 | KMNO/USD | 0.01848 | 59.944 | 49.288 | +3.76% | +1.42% | 1.36x | 16.2 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | ZEC/USD | 875.86 | 53.302 | 62.263 | +1.27% | -0.52% | 0.36x | 3.3 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XBT/USD | 48181.9 | 52.519 | 57.306 | +0.33% | -0.05% | 0.55x | 0.0 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 65.12 | 50.955 | 57.138 | +0.52% | +0.00% | 0.38x | 3.1 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.5329 | 45.571 | 47.655 | +0.44% | +0.03% | 0.78x | 4.2 | 2026-12-30T03:29:09.215602+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 83.160 | 0.06358 | +0.92% | 0.24x |
| 2 | CC/USD | 76.262 | 0.09309 | -0.67% | 1.31x |
| 3 | PENGU/USD | 67.555 | 0.003401 | +0.59% | 0.94x |
| 4 | VVV/USD | 64.266 | 36.337 | +0.52% | 1.43x |
| 5 | ZEC/USD | 62.263 | 875.86 | -0.52% | 0.36x |
| 6 | NIGHT/USD | 62.147 | 0.04202 | +0.12% | 0.89x |
| 7 | TAO/USD | 61.194 | 180.2057 | -0.64% | 2.34x |
| 8 | ETH/USD | 58.149 | 1544.38 | +0.00% | 1.63x |
| 9 | XBT/USD | 57.306 | 48181.9 | -0.05% | 0.55x |
| 10 | HYPE/USD | 57.138 | 65.12 | +0.00% | 0.38x |
| 11 | KMNO/USD | 49.288 | 0.01848 | +1.42% | 1.36x |
| 12 | UNI/USD | 47.655 | 4.5329 | +0.03% | 0.78x |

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

- Persisted scans: 5889; predictions: 56700; observations: 3556423.
- Matured sampled outcomes across 1/6/24/48h: 172763; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1158 (sampled only; not a success-rate estimate).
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

**Writer:** 52670677897 · **Generation:** 5889 · **Legacy run:** 52670677897
**Main quote time:** 2026-12-30T03:29:17.369336+00:00 · **Legacy report time:** 2026-12-30T03:29:58.931887+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06358 | 80.15 | +0.92% | 0.24x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 2 | CC/USD | 0.09309 | 75.98 | -0.67% | 1.31x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD | 180.2057 | 71.38 | -0.64% | 2.34x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 4 | VVV/USD ⭐ | 36.337 | 71.17 | +0.52% | 1.43x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | PENGU/USD | 0.003401 | 69.91 | +0.59% | 0.94x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1544.38 | 64.47 | +0.00% | 1.63x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | NIGHT/USD | 0.04202 | 61.65 | +0.12% | 0.89x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 8 | KMNO/USD ⭐ | 0.01848 | 59.94 | +1.42% | 1.36x | STRONG 80/100 | VERY_HIGH 73/100 | Watch |
| 9 | ZEC/USD | 875.86 | 53.30 | -0.52% | 0.36x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XBT/USD | 48181.9 | 52.52 | -0.05% | 0.55x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | HYPE/USD | 65.12 | 50.95 | +0.00% | 0.38x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.5329 | 45.57 | +0.03% | 0.78x | WEAK 43/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KMNO/USD ⭐ | 0.01855 | 76.32 | +1.42% | 1.36x | 3236 | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 2 | AVNT/USD | 0.05106 | 70.73 | +3.85% | 1.45x | 1494 | MODERATE 65/100 | EXTREME 99/100 | Do nothing |
| 3 | VVV/USD ⭐ | 36.211 | 61.87 | +0.52% | 1.43x | 14241 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, KMNO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
