# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T01:38:17.555909+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46211811188
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** a19034c0f014373feff65169e13068b4a5ddcdea (atomic ledger/results publication)
**Ledger generation:** 2234 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05459 | 91.242 | 79.491 | +3.67% | +1.51% | 1.42x | 1.8 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 43.95 | 61.202 | 50.414 | +0.41% | +0.07% | 2.04x | 2.3 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.401e-06 | 58.448 | 42.566 | +0.74% | +0.18% | 25.87x | 8.8 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.2921 | 56.148 | 49.482 | +2.04% | +1.09% | 1.12x | 0.7 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 5 | BCH/USD | 212.12 | 32.857 | 37.102 | +0.33% | +0.36% | 0.40x | 5.7 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.06596 | 31.473 | 32.220 | +0.81% | +0.23% | 0.81x | 9.1 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | SEI/USD | 0.03715 | 27.238 | 30.687 | +0.41% | -0.08% | 0.70x | 8.1 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | TON/USD | 0.958 | 23.254 | 28.842 | +0.31% | +0.00% | 0.44x | 10.5 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | TIA/USD | 0.327 | 21.994 | 30.350 | +0.34% | +0.21% | 0.06x | 6.1 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | TEL/USD | 0.002309 | 21.404 | 17.015 | +0.43% | -0.17% | 1.53x | 34.7 | 2026-11-29T01:38:10.218365+00:00 | Not calibrated | WEAK 21/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.491 | 0.05459 | +1.51% | 1.42x |
| 2 | LTC/USD | 50.414 | 43.95 | +0.07% | 2.04x |
| 3 | ONDO/USD | 49.482 | 0.2921 | +1.09% | 1.12x |
| 4 | PEPE/USD | 42.566 | 3.401e-06 | +0.18% | 25.87x |
| 5 | BCH/USD | 37.102 | 212.12 | +0.36% | 0.40x |
| 6 | SYRUP/USD | 32.220 | 0.06596 | +0.23% | 0.81x |
| 7 | SEI/USD | 30.687 | 0.03715 | -0.08% | 0.70x |
| 8 | TIA/USD | 30.350 | 0.327 | +0.21% | 0.06x |
| 9 | TON/USD | 28.842 | 0.958 | +0.00% | 0.44x |
| 10 | TEL/USD | 17.015 | 0.002309 | -0.17% | 1.53x |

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

- Persisted scans: 2234; predictions: 19629; observations: 1352940.
- Matured sampled outcomes across 1/6/24/48h: 48578; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46211811188 · **Generation:** 2234 · **Legacy run:** 46211811188
**Main quote time:** 2026-11-29T01:38:17.555909+00:00 · **Legacy report time:** 2026-11-29T01:39:01.822689+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05459 | 91.24 | +1.51% | 1.42x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 43.95 | 61.20 | +0.07% | 2.04x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.401e-06 | 58.45 | +0.18% | 25.87x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | ONDO/USD ⭐ | 0.2921 | 56.15 | +1.09% | 1.12x | STRONG 73/100 | HIGH 67/100 | Watch |
| 5 | BCH/USD | 212.12 | 32.86 | +0.36% | 0.40x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | SYRUP/USD | 0.06596 | 31.47 | +0.23% | 0.81x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 7 | SEI/USD | 0.03715 | 27.24 | -0.08% | 0.70x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | TON/USD | 0.958 | 23.25 | +0.00% | 0.44x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | TIA/USD | 0.327 | 21.99 | +0.21% | 0.06x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 10 | TEL/USD | 0.002309 | 21.40 | -0.17% | 1.53x | WEAK 21/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0546 | 98.62 | +1.51% | 1.42x | 17626 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.29268 | 70.33 | +1.09% | 1.12x | 4120 | STRONG 80/100 | HIGH 67/100 | Watch |
| 3 | LTC/USD ⭐ | 43.96 | 53.25 | +0.07% | 2.04x | 11007 | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.406e-06 | 48.28 | +0.18% | 25.87x | 5163 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, LTC/USD, PEPE/USD, ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
