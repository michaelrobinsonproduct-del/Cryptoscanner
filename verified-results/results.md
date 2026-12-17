# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T14:36:55.895777+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50076170048
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fc3f5f3de05c46a23ae30a5fc20d697ff8811631 (atomic ledger/results publication)
**Ledger generation:** 4500 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1439.43 | 109.803 | 96.463 | +5.93% | -0.33% | 2.75x | 0.1 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 7.47199 | 109.741 | 97.999 | +7.42% | -0.32% | 2.33x | 4.0 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.119423 | 106.813 | 88.769 | +5.29% | +0.61% | 3.30x | 4.1 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 159.3782 | 104.038 | 90.182 | +5.40% | -0.23% | 2.53x | 5.2 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5568 | 100.641 | 93.826 | +5.67% | +0.04% | 1.66x | 1.8 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1139 | 97.605 | 92.889 | +11.34% | +0.35% | 1.30x | 8.8 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DOT/USD | 0.569 | 87.706 | 86.204 | +6.61% | +0.09% | 1.11x | 1.8 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03419 | 87.428 | 87.749 | +5.17% | -0.78% | 1.36x | 2.9 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 65.27 | 87.066 | 73.292 | +2.72% | -0.25% | 3.74x | 1.5 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.819e-06 | 86.974 | 87.928 | +5.12% | -0.16% | 0.98x | 5.2 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ADA/USD | 0.12722 | 85.738 | 91.307 | +5.62% | -0.16% | 0.52x | 6.0 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 45181.5 | 81.314 | 74.098 | +2.73% | -0.21% | 1.83x | 0.0 | 2026-12-17T14:36:46.886701+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 97.999 | 7.47199 | -0.32% | 2.33x |
| 2 | ETH/USD | 96.463 | 1439.43 | -0.33% | 2.75x |
| 3 | SUI/USD | 93.826 | 0.5568 | +0.04% | 1.66x |
| 4 | ENA/USD | 92.889 | 0.1139 | +0.35% | 1.30x |
| 5 | ADA/USD | 91.307 | 0.12722 | -0.16% | 0.52x |
| 6 | TAO/USD | 90.182 | 159.3782 | -0.23% | 2.53x |
| 7 | XLM/USD | 88.769 | 0.119423 | +0.61% | 3.30x |
| 8 | PEPE/USD | 87.928 | 3.819e-06 | -0.16% | 0.98x |
| 9 | NIGHT/USD | 87.749 | 0.03419 | -0.78% | 1.36x |
| 10 | DOT/USD | 86.204 | 0.569 | +0.09% | 1.11x |
| 11 | XBT/USD | 74.098 | 45181.5 | -0.21% | 1.83x |
| 12 | HYPE/USD | 73.292 | 65.27 | -0.25% | 3.74x |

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

- Persisted scans: 4500; predictions: 43872; observations: 2720032.
- Matured sampled outcomes across 1/6/24/48h: 129771; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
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

**Writer:** 50076170048 · **Generation:** 4500 · **Legacy run:** 50076170048
**Main quote time:** 2026-12-17T14:36:55.895777+00:00 · **Legacy report time:** 2026-12-17T14:37:35.608199+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1439.43 | 109.80 | -0.33% | 2.75x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD | 7.47199 | 109.74 | -0.32% | 2.33x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD ⭐ | 0.119423 | 106.81 | +0.61% | 3.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 159.3782 | 104.04 | -0.23% | 2.53x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5568 | 100.64 | +0.04% | 1.66x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1139 | 97.60 | +0.35% | 1.30x | STRONG 94/100 | HIGH 55/100 | Watch |
| 7 | DOT/USD | 0.569 | 87.71 | +0.09% | 1.11x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 8 | NIGHT/USD | 0.03419 | 87.43 | -0.78% | 1.36x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 65.27 | 87.07 | -0.25% | 3.74x | STRONG 74/100 | HIGH 61/100 | Watch |
| 10 | PEPE/USD | 3.819e-06 | 86.97 | -0.16% | 0.98x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 11 | ADA/USD | 0.12722 | 85.74 | -0.16% | 0.52x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 45181.5 | 81.31 | -0.21% | 1.83x | MODERATE 61/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.11942 | 100.00 | +0.61% | 3.30x | 9007 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1138 | 85.60 | +0.35% | 1.30x | 6957 | STRONG 83/100 | HIGH 61/100 | Watch |

**Same-run overlap:** XLM/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
