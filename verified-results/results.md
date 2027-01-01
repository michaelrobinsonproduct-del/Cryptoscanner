# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T09:47:15.668987+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53120554681
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc8729d41bd452b06cabeabc9fb6530f8bd0de94 (atomic ledger/results publication)
**Ledger generation:** 6138 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.618 | 91.308 | 86.923 | +4.83% | +0.87% | 1.00x | 3.8 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 2 | LINK/USD | 7.50169 | 79.082 | 63.608 | +1.36% | +0.09% | 2.85x | 1.9 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04342 | 77.740 | 86.922 | +7.02% | -0.14% | 0.15x | 13.9 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ETH/USD | 1610.3 | 75.756 | 60.582 | +0.80% | +0.03% | 4.44x | 0.1 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 70.91 | 70.014 | 62.892 | +1.33% | +0.33% | 1.55x | 2.8 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | DGAI/USD | 0.75876 | 68.406 | 69.320 | +4.03% | -0.33% | 1.07x | 7.2 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 60.55 | 64.575 | 63.784 | +1.37% | +0.10% | 1.03x | 1.7 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 49498.8 | 58.827 | 57.371 | +0.34% | -0.04% | 1.16x | 0.0 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.74756 | 58.368 | 62.727 | +1.19% | +0.22% | 0.45x | 1.2 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 1026.11 | 57.857 | 63.916 | +1.48% | -0.00% | 0.40x | 2.9 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | VVV/USD | 35.431 | 57.334 | 65.609 | +1.99% | -0.03% | 0.19x | 4.2 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0465 | 56.453 | 53.181 | +0.94% | +0.15% | 1.25x | 0.3 | 2027-01-01T09:47:07.969263+00:00 | Not calibrated | MODERATE 53/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 86.923 | 2.618 | +0.87% | 1.00x |
| 2 | NIGHT/USD | 86.922 | 0.04342 | -0.14% | 0.15x |
| 3 | DGAI/USD | 69.320 | 0.75876 | -0.33% | 1.07x |
| 4 | VVV/USD | 65.609 | 35.431 | -0.03% | 0.19x |
| 5 | ZEC/USD | 63.916 | 1026.11 | -0.00% | 0.40x |
| 6 | SOL/USD | 63.784 | 60.55 | +0.10% | 1.03x |
| 7 | LINK/USD | 63.608 | 7.50169 | +0.09% | 2.85x |
| 8 | HYPE/USD | 62.892 | 70.91 | +0.33% | 1.55x |
| 9 | XRP/USD | 62.727 | 0.74756 | +0.22% | 0.45x |
| 10 | ETH/USD | 60.582 | 1610.3 | +0.03% | 4.44x |
| 11 | XBT/USD | 57.371 | 49498.8 | -0.04% | 1.16x |
| 12 | XDG/USD | 53.181 | 0.0465 | +0.15% | 1.25x |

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

- Persisted scans: 6138; predictions: 59547; observations: 3707070.
- Matured sampled outcomes across 1/6/24/48h: 184812; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1399 (sampled only; not a success-rate estimate).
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

**Writer:** 53120554681 · **Generation:** 6138 · **Legacy run:** 53120554681
**Main quote time:** 2027-01-01T09:47:15.668987+00:00 · **Legacy report time:** 2027-01-01T09:48:06.797048+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.618 | 91.31 | +0.87% | 1.00x | STRONG 91/100 | HIGH 62/100 | Watch |
| 2 | LINK/USD | 7.50169 | 79.08 | +0.09% | 2.85x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD | 0.04342 | 77.74 | -0.14% | 0.15x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 4 | ETH/USD | 1610.3 | 75.76 | +0.03% | 4.44x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 70.91 | 70.01 | +0.33% | 1.55x | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 6 | DGAI/USD | 0.75876 | 68.41 | -0.33% | 1.07x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD ⭐ | 60.55 | 64.57 | +0.10% | 1.03x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD | 49498.8 | 58.83 | -0.04% | 1.16x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD | 0.74756 | 58.37 | +0.22% | 0.45x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 1026.11 | 57.86 | -0.00% | 0.40x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | VVV/USD | 35.431 | 57.33 | -0.03% | 0.19x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.0465 | 56.45 | +0.15% | 1.25x | MODERATE 53/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6229 | 95.00 | +0.87% | 1.00x | 21345 | STRONG 93/100 | HIGH 62/100 | Watch |
| 2 | DRIFT/USD | 0.006776 | 78.28 | +0.36% | 1.06x | 6099 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 3 | SOL/USD ⭐ | 60.54 | 65.39 | +0.10% | 1.03x | 33332 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
