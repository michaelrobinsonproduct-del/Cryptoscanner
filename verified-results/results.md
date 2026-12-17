# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T05:21:17.657273+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49982057353
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa761232aceaa2cda476d05207006443588dffd7 (atomic ledger/results publication)
**Ledger generation:** 4460 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.33666 | 108.439 | 89.433 | +5.47% | +0.80% | 3.58x | 5.5 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1084 | 84.134 | 86.110 | +5.96% | -0.09% | 0.85x | 9.2 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XRP/USD | 0.74419 | 81.123 | 65.881 | +1.56% | +0.05% | 6.17x | 0.1 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1397.43 | 81.102 | 74.860 | +2.84% | +0.18% | 1.53x | 0.1 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 156.1354 | 78.169 | 71.309 | +3.25% | +0.70% | 1.34x | 8.2 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 45042 | 74.035 | 71.877 | +2.41% | +0.13% | 1.15x | 0.0 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.765e-06 | 72.047 | 76.441 | +3.63% | -0.37% | 0.75x | 2.7 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.65 | 71.599 | 77.483 | +3.32% | -0.17% | 0.49x | 1.5 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5456 | 69.581 | 53.571 | +2.23% | +0.20% | 5.82x | 1.8 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.03379 | 67.708 | 72.069 | +3.94% | +0.06% | 0.53x | 5.9 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 55.48 | 67.650 | 71.292 | +2.46% | +0.02% | 0.63x | 1.8 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5404 | 66.825 | 70.233 | +2.56% | +0.22% | 0.55x | 1.9 | 2026-12-17T05:21:09.345954+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 89.433 | 7.33666 | +0.80% | 3.58x |
| 2 | ENA/USD | 86.110 | 0.1084 | -0.09% | 0.85x |
| 3 | HYPE/USD | 77.483 | 65.65 | -0.17% | 0.49x |
| 4 | PEPE/USD | 76.441 | 3.765e-06 | -0.37% | 0.75x |
| 5 | ETH/USD | 74.860 | 1397.43 | +0.18% | 1.53x |
| 6 | NIGHT/USD | 72.069 | 0.03379 | +0.06% | 0.53x |
| 7 | XBT/USD | 71.877 | 45042 | +0.13% | 1.15x |
| 8 | TAO/USD | 71.309 | 156.1354 | +0.70% | 1.34x |
| 9 | SOL/USD | 71.292 | 55.48 | +0.02% | 0.63x |
| 10 | SUI/USD | 70.233 | 0.5404 | +0.22% | 0.55x |
| 11 | XRP/USD | 65.881 | 0.74419 | +0.05% | 6.17x |
| 12 | DOT/USD | 53.571 | 0.5456 | +0.20% | 5.82x |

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

- Persisted scans: 4460; predictions: 43392; observations: 2696113.
- Matured sampled outcomes across 1/6/24/48h: 127884; gap abstentions: 40755. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49982057353 · **Generation:** 4460 · **Legacy run:** 49982057353
**Main quote time:** 2026-12-17T05:21:17.657273+00:00 · **Legacy report time:** 2026-12-17T05:21:50.316336+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.33666 | 108.44 | +0.80% | 3.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD | 0.1084 | 84.13 | -0.09% | 0.85x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | XRP/USD | 0.74419 | 81.12 | +0.05% | 6.17x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1397.43 | 81.10 | +0.18% | 1.53x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD ⭐ | 156.1354 | 78.17 | +0.70% | 1.34x | STRONG 94/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 45042 | 74.04 | +0.13% | 1.15x | STRONG 72/100 | HIGH 62/100 | Watch |
| 7 | PEPE/USD | 3.765e-06 | 72.05 | -0.37% | 0.75x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | HYPE/USD | 65.65 | 71.60 | -0.17% | 0.49x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 9 | DOT/USD | 0.5456 | 69.58 | +0.20% | 5.82x | STRONG 90/100 | HIGH 55/100 | Watch |
| 10 | NIGHT/USD | 0.03379 | 67.71 | +0.06% | 0.53x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 55.48 | 67.65 | +0.02% | 0.63x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5404 | 66.83 | +0.22% | 0.55x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.32557 | 100.00 | +0.80% | 3.58x | 7177 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1397.37 | 88.59 | +0.18% | 1.53x | 53300 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 45026.6 | 81.48 | +0.13% | 1.15x | 208610 | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD ⭐ | 155.8656 | 75.89 | +0.70% | 1.34x | 7425 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, ETH/USD, TAO/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
