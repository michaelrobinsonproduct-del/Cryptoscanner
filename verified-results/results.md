# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T15:48:59.570790+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46280104159
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2e213097867d1cc73081cc9cc559e0f3eb257dd0 (atomic ledger/results publication)
**Ledger generation:** 2321 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 741.53 | 93.718 | 74.882 | +3.10% | +0.77% | 17.45x | 3.6 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 64.64 | 88.606 | 75.655 | +3.06% | +0.20% | 2.19x | 1.5 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | FUN/USD | 0.01117 | 84.801 | 71.914 | +10.48% | +1.27% | 1.65x | 9.0 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | W/USD | 0.00914 | 81.100 | 62.713 | +5.30% | +1.10% | 2.29x | 10.9 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0579026 | 77.951 | 62.041 | +2.11% | +0.18% | 2.77x | 0.4 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.492e-06 | 75.175 | 68.570 | +3.44% | +0.20% | 1.56x | 2.9 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | NIGHT/USD | 0.05386 | 74.366 | 67.234 | +2.28% | -1.57% | 2.89x | 7.4 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | LIGHTER/USD | 2.834 | 68.710 | 67.547 | +11.01% | +0.93% | 0.65x | 21.2 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | SOL/USD | 72.04 | 67.658 | 69.800 | +2.21% | +0.21% | 0.68x | 1.4 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1659 | 61.472 | 60.473 | +0.79% | +0.08% | 1.06x | 0.1 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DRV/USD | 0.3617 | 56.446 | 60.088 | +4.58% | +0.02% | 0.63x | 9.1 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | XRP/USD | 0.9445 | 55.550 | 58.807 | +0.56% | +0.06% | 0.65x | 0.2 | 2026-11-29T15:48:52.965062+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 75.655 | 64.64 | +0.20% | 2.19x |
| 2 | ZEC/USD | 74.882 | 741.53 | +0.77% | 17.45x |
| 3 | FUN/USD | 71.914 | 0.01117 | +1.27% | 1.65x |
| 4 | SOL/USD | 69.800 | 72.04 | +0.21% | 0.68x |
| 5 | PEPE/USD | 68.570 | 3.492e-06 | +0.20% | 1.56x |
| 6 | LIGHTER/USD | 67.547 | 2.834 | +0.93% | 0.65x |
| 7 | NIGHT/USD | 67.234 | 0.05386 | -1.57% | 2.89x |
| 8 | W/USD | 62.713 | 0.00914 | +1.10% | 2.29x |
| 9 | XDG/USD | 62.041 | 0.0579026 | +0.18% | 2.77x |
| 10 | ETH/USD | 60.473 | 1659 | +0.08% | 1.06x |
| 11 | DRV/USD | 60.088 | 0.3617 | +0.02% | 0.63x |
| 12 | XRP/USD | 58.807 | 0.9445 | +0.06% | 0.65x |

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

- Persisted scans: 2321; predictions: 20265; observations: 1405903.
- Matured sampled outcomes across 1/6/24/48h: 51367; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46280104159 · **Generation:** 2321 · **Legacy run:** 46280104159
**Main quote time:** 2026-11-29T15:48:59.570790+00:00 · **Legacy report time:** 2026-11-29T15:50:00.683911+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 741.53 | 93.72 | +0.77% | 17.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 64.64 | 88.61 | +0.20% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FUN/USD ⭐ | 0.01117 | 84.80 | +1.27% | 1.65x | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 4 | W/USD | 0.00914 | 81.10 | +1.10% | 2.29x | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0579026 | 77.95 | +0.18% | 2.77x | STRONG 94/100 | HIGH 55/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.492e-06 | 75.17 | +0.20% | 1.56x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | NIGHT/USD | 0.05386 | 74.37 | -1.57% | 2.89x | MODERATE 67/100 | HIGH 65/100 | Do nothing |
| 8 | LIGHTER/USD | 2.834 | 68.71 | +0.93% | 0.65x | MODERATE 54/100 | EXTREME 87/100 | Do nothing |
| 9 | SOL/USD | 72.04 | 67.66 | +0.21% | 0.68x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD ⭐ | 1659 | 61.47 | +0.08% | 1.06x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 11 | DRV/USD | 0.3617 | 56.45 | +0.02% | 0.63x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 12 | XRP/USD | 0.9445 | 55.55 | +0.06% | 0.65x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.72 | 92.56 | +0.20% | 2.19x | 14696 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 742.25 | 87.51 | +0.77% | 17.45x | 17215 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.491e-06 | 84.56 | +0.20% | 1.56x | 6263 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0579297 | 78.01 | +0.18% | 2.77x | 6446 | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | FUN/USD ⭐ | 0.01121 | 77.27 | +1.27% | 1.65x | 3855 | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 6 | ETH/USD ⭐ | 1659.06 | 61.84 | +0.08% | 1.06x | 34466 | MODERATE 66/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, HYPE/USD, FUN/USD, XDG/USD, PEPE/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
