# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T02:37:18.846315+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47736528004
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7bde5943c8c89f820b500ac2b7a3c50e74b8710c (atomic ledger/results publication)
**Ledger generation:** 3329 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.77672 | 73.485 | 61.779 | +0.98% | -0.66% | 3.40x | 0.1 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0493679 | 71.302 | 60.088 | +0.76% | -0.45% | 2.35x | 0.4 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HBAR/USD | 0.05024 | 70.459 | 57.045 | +0.72% | -0.32% | 3.07x | 6.0 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 303.39 | 69.437 | 63.482 | +1.73% | +0.30% | 1.45x | 7.3 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | QNT/USD | 121.21 | 65.001 | 57.148 | +0.99% | -0.62% | 2.09x | 4.1 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.564e-06 | 64.083 | 63.158 | +1.57% | -0.08% | 1.13x | 5.6 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LTC/USD | 35.11 | 62.423 | 62.255 | +1.24% | -0.87% | 1.45x | 2.8 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 46943.8 | 61.775 | 63.410 | +1.20% | -0.31% | 0.99x | 0.0 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1454.32 | 60.450 | 65.319 | +1.65% | -0.35% | 0.69x | 2.5 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 61.53 | 59.687 | 58.537 | +0.62% | -0.49% | 1.36x | 1.6 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SUI/USD | 0.591 | 59.116 | 58.556 | +0.75% | +0.07% | 1.02x | 3.4 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XLM/USD | 0.120398 | 51.922 | 56.788 | +0.62% | -0.26% | 0.64x | 5.1 | 2026-12-07T02:37:09.371456+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 65.319 | 1454.32 | -0.35% | 0.69x |
| 2 | XMR/USD | 63.482 | 303.39 | +0.30% | 1.45x |
| 3 | XBT/USD | 63.410 | 46943.8 | -0.31% | 0.99x |
| 4 | PEPE/USD | 63.158 | 3.564e-06 | -0.08% | 1.13x |
| 5 | LTC/USD | 62.255 | 35.11 | -0.87% | 1.45x |
| 6 | XRP/USD | 61.779 | 0.77672 | -0.66% | 3.40x |
| 7 | XDG/USD | 60.088 | 0.0493679 | -0.45% | 2.35x |
| 8 | SUI/USD | 58.556 | 0.591 | +0.07% | 1.02x |
| 9 | SOL/USD | 58.537 | 61.53 | -0.49% | 1.36x |
| 10 | QNT/USD | 57.148 | 121.21 | -0.62% | 2.09x |
| 11 | HBAR/USD | 57.045 | 0.05024 | -0.32% | 3.07x |
| 12 | XLM/USD | 56.788 | 0.120398 | -0.26% | 0.64x |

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

- Persisted scans: 3329; predictions: 30872; observations: 2019096.
- Matured sampled outcomes across 1/6/24/48h: 87164; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 602 (sampled only; not a success-rate estimate).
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

**Writer:** 47736528004 · **Generation:** 3329 · **Legacy run:** 47736528004
**Main quote time:** 2026-12-07T02:37:18.846315+00:00 · **Legacy report time:** 2026-12-07T02:37:47.205889+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.77672 | 73.49 | -0.66% | 3.40x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD | 0.0493679 | 71.30 | -0.45% | 2.35x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | HBAR/USD | 0.05024 | 70.46 | -0.32% | 3.07x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD ⭐ | 303.39 | 69.44 | +0.30% | 1.45x | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | QNT/USD | 121.21 | 65.00 | -0.62% | 2.09x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.564e-06 | 64.08 | -0.08% | 1.13x | WEAK 42/100 | HIGH 68/100 | Watch |
| 7 | LTC/USD | 35.11 | 62.42 | -0.87% | 1.45x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 46943.8 | 61.78 | -0.31% | 0.99x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1454.32 | 60.45 | -0.35% | 0.69x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 61.53 | 59.69 | -0.49% | 1.36x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 11 | SUI/USD ⭐ | 0.591 | 59.12 | +0.07% | 1.02x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 12 | XLM/USD | 0.120398 | 51.92 | -0.26% | 0.64x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 303.2 | 59.68 | +0.30% | 1.45x | 13620 | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD | 0.12557 | 57.87 | +0.44% | 1.55x | 28851 | MODERATE 64/100 | HIGH 67/100 | Watch |
| 3 | SUI/USD ⭐ | 0.591 | 54.51 | +0.07% | 1.02x | 11468 | MODERATE 62/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
