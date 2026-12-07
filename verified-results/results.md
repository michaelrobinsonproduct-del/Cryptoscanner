# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T09:03:02.240944+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47785486999
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f3fdab247561a4e5221bc041126ac14e76061ffe (atomic ledger/results publication)
**Ledger generation:** 3368 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.809e-06 | 115.662 | 96.057 | +8.55% | +1.10% | 2.41x | 7.9 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.80948 | 107.643 | 91.533 | +5.24% | +0.22% | 3.16x | 0.2 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1505.4 | 106.700 | 91.084 | +5.22% | +0.12% | 2.99x | 0.9 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 48610.3 | 100.910 | 87.078 | +4.80% | +0.37% | 2.20x | 3.0 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.0506525 | 89.416 | 75.721 | +3.38% | +0.01% | 2.36x | 5.8 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XMR/USD | 311.09 | 77.808 | 80.202 | +4.31% | +0.26% | 0.63x | 10.0 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04667 | 77.794 | 63.651 | +2.84% | -0.17% | 5.51x | 2.1 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | VVV/USD | 24.638 | 74.389 | 78.527 | +4.99% | +0.82% | 0.18x | 11.0 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LTC/USD | 35.2 | 74.014 | 64.075 | +1.50% | -1.01% | 10.97x | 2.8 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Watch | WATCH |
| 10 | SOL/USD | 62.63 | 73.915 | 71.144 | +2.42% | -0.10% | 1.32x | 1.6 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TAO/USD | 160.3477 | 73.589 | 74.385 | +3.34% | -0.35% | 1.10x | 8.0 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6033 | 73.382 | 73.271 | +2.85% | +0.12% | 0.95x | 3.3 | 2026-12-07T09:02:56.529071+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 96.057 | 3.809e-06 | +1.10% | 2.41x |
| 2 | XRP/USD | 91.533 | 0.80948 | +0.22% | 3.16x |
| 3 | ETH/USD | 91.084 | 1505.4 | +0.12% | 2.99x |
| 4 | XBT/USD | 87.078 | 48610.3 | +0.37% | 2.20x |
| 5 | XMR/USD | 80.202 | 311.09 | +0.26% | 0.63x |
| 6 | VVV/USD | 78.527 | 24.638 | +0.82% | 0.18x |
| 7 | XDG/USD | 75.721 | 0.0506525 | +0.01% | 2.36x |
| 8 | TAO/USD | 74.385 | 160.3477 | -0.35% | 1.10x |
| 9 | SUI/USD | 73.271 | 0.6033 | +0.12% | 0.95x |
| 10 | SOL/USD | 71.144 | 62.63 | -0.10% | 1.32x |
| 11 | LTC/USD | 64.075 | 35.2 | -1.01% | 10.97x |
| 12 | NIGHT/USD | 63.651 | 0.04667 | -0.17% | 5.51x |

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

- Persisted scans: 3368; predictions: 31340; observations: 2042808.
- Matured sampled outcomes across 1/6/24/48h: 88793; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47785486999 · **Generation:** 3368 · **Legacy run:** 47785486999
**Main quote time:** 2026-12-07T09:03:02.240944+00:00 · **Legacy report time:** 2026-12-07T09:03:32.104565+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.809e-06 | 115.66 | +1.10% | 2.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.80948 | 107.64 | +0.22% | 3.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1505.4 | 106.70 | +0.12% | 2.99x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 48610.3 | 100.91 | +0.37% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD | 0.0506525 | 89.42 | +0.01% | 2.36x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | XMR/USD | 311.09 | 77.81 | +0.26% | 0.63x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD | 0.04667 | 77.79 | -0.17% | 5.51x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | VVV/USD | 24.638 | 74.39 | +0.82% | 0.18x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 9 | LTC/USD | 35.2 | 74.01 | -1.01% | 10.97x | MODERATE 67/100 | HIGH 65/100 | Watch |
| 10 | SOL/USD | 62.63 | 73.91 | -0.10% | 1.32x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | TAO/USD | 160.3477 | 73.59 | -0.35% | 1.10x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.6033 | 73.38 | +0.12% | 0.95x | MODERATE 57/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1504.48 | 100.00 | +0.12% | 2.99x | 56519 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 48575.7 | 100.00 | +0.37% | 2.20x | 192398 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.80935 | 100.00 | +0.22% | 3.16x | 47271 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.811e-06 | 98.43 | +1.10% | 2.41x | 11400 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD, XRP/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
