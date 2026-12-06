# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T15:37:15.177406+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47667757739
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9ee06622f2853462f0f98c258cf436686ef34fba (atomic ledger/results publication)
**Ledger generation:** 3263 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0496786 | 119.319 | 97.815 | +11.66% | +1.59% | 2.35x | 4.4 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | INJ/USD | 5.439 | 118.197 | 97.243 | +11.48% | +1.19% | 5.27x | 5.5 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 46725.7 | 117.420 | 99.989 | +8.59% | +1.11% | 2.19x | 0.0 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.78144 | 116.128 | 95.529 | +6.02% | +1.12% | 3.29x | 3.2 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | QNT/USD | 118.42 | 115.463 | 93.764 | +5.96% | +1.34% | 3.04x | 1.7 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SUI/USD | 0.6007 | 111.172 | 97.502 | +7.08% | +1.13% | 1.80x | 5.0 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ADA/USD | 0.130647 | 110.428 | 93.911 | +7.04% | +2.46% | 1.42x | 12.2 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 61.77 | 105.763 | 98.380 | +9.23% | +0.47% | 1.50x | 3.2 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ETH/USD | 1439.81 | 105.151 | 99.097 | +8.43% | +0.64% | 1.28x | 1.8 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04635 | 104.494 | 92.724 | +7.44% | +1.87% | 1.24x | 2.2 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TAO/USD | 156.422 | 98.313 | 97.289 | +8.53% | +0.78% | 0.71x | 5.4 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.0362 | 95.022 | 95.912 | +7.78% | +0.46% | 0.68x | 8.2 | 2026-12-06T15:37:06.263934+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46725.7 | +1.11% | 2.19x |
| 2 | ETH/USD | 99.097 | 1439.81 | +0.64% | 1.28x |
| 3 | SOL/USD | 98.380 | 61.77 | +0.47% | 1.50x |
| 4 | XDG/USD | 97.815 | 0.0496786 | +1.59% | 2.35x |
| 5 | SUI/USD | 97.502 | 0.6007 | +1.13% | 1.80x |
| 6 | TAO/USD | 97.289 | 156.422 | +0.78% | 0.71x |
| 7 | INJ/USD | 97.243 | 5.439 | +1.19% | 5.27x |
| 8 | UNI/USD | 95.912 | 4.0362 | +0.46% | 0.68x |
| 9 | XRP/USD | 95.529 | 0.78144 | +1.12% | 3.29x |
| 10 | ADA/USD | 93.911 | 0.130647 | +2.46% | 1.42x |
| 11 | QNT/USD | 93.764 | 118.42 | +1.34% | 3.04x |
| 12 | NIGHT/USD | 92.724 | 0.04635 | +1.87% | 1.24x |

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

- Persisted scans: 3263; predictions: 30117; observations: 1978987.
- Matured sampled outcomes across 1/6/24/48h: 84562; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 550 (sampled only; not a success-rate estimate).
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

**Writer:** 47667757739 · **Generation:** 3263 · **Legacy run:** 47667757739
**Main quote time:** 2026-12-06T15:37:15.177406+00:00 · **Legacy report time:** 2026-12-06T15:37:54.389098+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0496786 | 119.32 | +1.59% | 2.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | INJ/USD ⭐ | 5.439 | 118.20 | +1.19% | 5.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 46725.7 | 117.42 | +1.11% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.78144 | 116.13 | +1.12% | 3.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD ⭐ | 118.42 | 115.46 | +1.34% | 3.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.6007 | 111.17 | +1.13% | 1.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ADA/USD | 0.130647 | 110.43 | +2.46% | 1.42x | STRONG 90/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD ⭐ | 61.77 | 105.76 | +0.47% | 1.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ETH/USD ⭐ | 1439.81 | 105.15 | +0.64% | 1.28x | STRONG 95/100 | HIGH 55/100 | Watch |
| 10 | NIGHT/USD ⭐ | 0.04635 | 104.49 | +1.87% | 1.24x | STRONG 95/100 | HIGH 62/100 | Watch |
| 11 | TAO/USD | 156.422 | 98.31 | +0.78% | 0.71x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.0362 | 95.02 | +0.46% | 0.68x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1439.4 | 100.00 | +0.64% | 1.28x | 72957 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | INJ/USD ⭐ | 5.451 | 100.00 | +1.19% | 5.27x | 20706 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | QNT/USD ⭐ | 118.43 | 100.00 | +1.34% | 3.04x | 10452 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 61.83 | 100.00 | +0.47% | 1.50x | 64704 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.7825 | 100.00 | +1.12% | 3.29x | 57422 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.6007 | 99.94 | +1.13% | 1.80x | 16940 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XDG/USD ⭐ | 0.0496666 | 99.85 | +1.59% | 2.35x | 20220 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | LTC/USD | 33.89 | 99.48 | +1.29% | 1.38x | 20026 | STRONG 95/100 | HIGH 55/100 | Watch |
| 9 | XBT/USD ⭐ | 46726.8 | 98.88 | +1.11% | 2.19x | 238605 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | NIGHT/USD ⭐ | 0.0464 | 98.57 | +1.87% | 1.24x | 33061 | STRONG 94/100 | HIGH 62/100 | Watch |
| 11 | NEAR/USD | 2.9809 | 92.91 | +0.38% | 1.96x | 30010 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 12 | BNB/USD | 457.23 | 90.45 | +0.77% | 1.17x | 9418 | STRONG 80/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDG/USD, INJ/USD, XBT/USD, XRP/USD, QNT/USD, SUI/USD, SOL/USD, ETH/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
