# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T08:32:58.002682+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47780839054
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1e649e11d0339cb060e0d257fe7f8dc2bcea405b (atomic ledger/results publication)
**Ledger generation:** 3365 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.719 | 97.682 | 82.641 | +5.34% | +0.01% | 8.67x | 7.7 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.746e-06 | 97.519 | 94.652 | +6.75% | +0.84% | 0.87x | 10.7 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ETH/USD | 1506.2 | 95.741 | 89.848 | +5.28% | +0.39% | 1.39x | 4.2 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ADA/USD | 0.131649 | 83.894 | 67.551 | +2.14% | +0.27% | 4.99x | 4.9 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 48450.5 | 83.145 | 86.148 | +4.45% | +0.33% | 0.53x | 0.0 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TAO/USD | 160.0368 | 79.564 | 74.529 | +3.14% | +0.34% | 1.33x | 4.9 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 62.73 | 78.733 | 72.289 | +2.58% | +0.22% | 1.53x | 1.6 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XRP/USD | 0.80166 | 78.241 | 83.292 | +4.22% | +0.52% | 0.23x | 2.5 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XMR/USD | 309.49 | 75.909 | 76.090 | +3.78% | -0.19% | 1.08x | 10.7 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6008 | 75.875 | 71.113 | +2.42% | +0.35% | 1.30x | 1.7 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0505141 | 69.241 | 73.294 | +3.10% | +0.20% | 0.49x | 6.7 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.8978 | 67.197 | 57.137 | +0.62% | +0.81% | 1.60x | 4.5 | 2026-12-07T08:32:50.713757+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 94.652 | 3.746e-06 | +0.84% | 0.87x |
| 2 | ETH/USD | 89.848 | 1506.2 | +0.39% | 1.39x |
| 3 | XBT/USD | 86.148 | 48450.5 | +0.33% | 0.53x |
| 4 | XRP/USD | 83.292 | 0.80166 | +0.52% | 0.23x |
| 5 | VVV/USD | 82.641 | 24.719 | +0.01% | 8.67x |
| 6 | XMR/USD | 76.090 | 309.49 | -0.19% | 1.08x |
| 7 | TAO/USD | 74.529 | 160.0368 | +0.34% | 1.33x |
| 8 | XDG/USD | 73.294 | 0.0505141 | +0.20% | 0.49x |
| 9 | SOL/USD | 72.289 | 62.73 | +0.22% | 1.53x |
| 10 | SUI/USD | 71.113 | 0.6008 | +0.35% | 1.30x |
| 11 | ADA/USD | 67.551 | 0.131649 | +0.27% | 4.99x |
| 12 | NEAR/USD | 57.137 | 2.8978 | +0.81% | 1.60x |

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

- Persisted scans: 3365; predictions: 31304; observations: 2040984.
- Matured sampled outcomes across 1/6/24/48h: 88656; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47780839054 · **Generation:** 3365 · **Legacy run:** 47780839054
**Main quote time:** 2026-12-07T08:32:58.002682+00:00 · **Legacy report time:** 2026-12-07T08:33:26.550907+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.719 | 97.68 | +0.01% | 8.67x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD | 3.746e-06 | 97.52 | +0.84% | 0.87x | STRONG 74/100 | HIGH 68/100 | Watch |
| 3 | ETH/USD ⭐ | 1506.2 | 95.74 | +0.39% | 1.39x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ADA/USD | 0.131649 | 83.89 | +0.27% | 4.99x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD | 48450.5 | 83.15 | +0.33% | 0.53x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 6 | TAO/USD ⭐ | 160.0368 | 79.56 | +0.34% | 1.33x | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD ⭐ | 62.73 | 78.73 | +0.22% | 1.53x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 8 | XRP/USD | 0.80166 | 78.24 | +0.52% | 0.23x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 9 | XMR/USD | 309.49 | 75.91 | -0.19% | 1.08x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 10 | SUI/USD ⭐ | 0.6008 | 75.87 | +0.35% | 1.30x | STRONG 93/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD | 0.0505141 | 69.24 | +0.20% | 0.49x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 12 | NEAR/USD | 2.8978 | 67.20 | +0.81% | 1.60x | STRONG 79/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1507.11 | 93.59 | +0.39% | 1.39x | 56043 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 62.73 | 82.62 | +0.22% | 1.53x | 51321 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 160.2996 | 79.05 | +0.34% | 1.33x | 10875 | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6012 | 74.15 | +0.35% | 1.30x | 11603 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, TAO/USD, SOL/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
