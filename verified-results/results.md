# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T14:58:10.168231+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52546219965
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8876554c74e51f763508348264c1b79852a69054 (atomic ledger/results publication)
**Ledger generation:** 5816 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 842.21 | 93.853 | 75.742 | +3.08% | +0.62% | 16.09x | 1.7 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 37.823 | 91.130 | 73.195 | +3.02% | +0.59% | 3.37x | 5.8 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.09347 | 87.559 | 83.497 | +5.62% | +0.35% | 1.23x | 4.3 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003492 | 82.881 | 79.027 | +10.12% | +0.72% | 1.03x | 5.7 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LTC/USD | 40.05 | 70.176 | 56.546 | +0.58% | -0.27% | 4.20x | 5.0 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XMR/USD | 397.91 | 69.655 | 53.323 | +1.20% | +0.43% | 2.42x | 2.8 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2372 | 62.540 | 62.377 | +1.41% | +0.24% | 0.90x | 4.9 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.1084 | 52.614 | 54.468 | +1.68% | +0.72% | 0.45x | 6.5 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | STRK/USD | 0.05672 | 52.472 | 60.204 | +4.07% | -1.63% | 1.04x | 19.4 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.764e-06 | 52.244 | 36.978 | +0.27% | +0.05% | 2.55x | 2.7 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286447 | 36.180 | 41.151 | +0.76% | +0.03% | 0.49x | 2.7 | 2026-12-29T14:58:01.104836+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 83.497 | 0.09347 | +0.35% | 1.23x |
| 2 | PENGU/USD | 79.027 | 0.003492 | +0.72% | 1.03x |
| 3 | ZEC/USD | 75.742 | 842.21 | +0.62% | 16.09x |
| 4 | VVV/USD | 73.195 | 37.823 | +0.59% | 3.37x |
| 5 | NEAR/USD | 62.377 | 2.2372 | +0.24% | 0.90x |
| 6 | STRK/USD | 60.204 | 0.05672 | -1.63% | 1.04x |
| 7 | LTC/USD | 56.546 | 40.05 | -0.27% | 4.20x |
| 8 | ALGO/USD | 54.468 | 0.1084 | +0.72% | 0.45x |
| 9 | XMR/USD | 53.323 | 397.91 | +0.43% | 2.42x |
| 10 | TRX/USD | 41.151 | 0.286447 | +0.03% | 0.49x |
| 11 | PEPE/USD | 36.978 | 3.764e-06 | +0.05% | 2.55x |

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

- Persisted scans: 5816; predictions: 55863; observations: 3512294.
- Matured sampled outcomes across 1/6/24/48h: 170022; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52546219965 · **Generation:** 5816 · **Legacy run:** 52546219965
**Main quote time:** 2026-12-29T14:58:10.168231+00:00 · **Legacy report time:** 2026-12-29T14:58:47.459653+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 842.21 | 93.85 | +0.62% | 16.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 37.823 | 91.13 | +0.59% | 3.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.09347 | 87.56 | +0.35% | 1.23x | STRONG 89/100 | HIGH 62/100 | Watch |
| 4 | PENGU/USD ⭐ | 0.003492 | 82.88 | +0.72% | 1.03x | STRONG 86/100 | HIGH 62/100 | Watch |
| 5 | LTC/USD | 40.05 | 70.18 | -0.27% | 4.20x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | XMR/USD | 397.91 | 69.65 | +0.43% | 2.42x | STRONG 90/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 2.2372 | 62.54 | +0.24% | 0.90x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 8 | ALGO/USD | 0.1084 | 52.61 | +0.72% | 0.45x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | STRK/USD | 0.05672 | 52.47 | -1.63% | 1.04x | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing |
| 10 | PEPE/USD | 3.764e-06 | 52.24 | +0.05% | 2.55x | STRONG 71/100 | HIGH 60/100 | Watch |
| 11 | TRX/USD | 0.286447 | 36.18 | +0.03% | 0.49x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 841.45 | 87.27 | +0.62% | 16.09x | 26919 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 37.752 | 82.38 | +0.59% | 3.37x | 18214 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.09332 | 81.79 | +0.35% | 1.23x | 13721 | STRONG 86/100 | HIGH 62/100 | Watch |
| 4 | PENGU/USD ⭐ | 0.003486 | 76.39 | +0.72% | 1.03x | 4834 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, VVV/USD, CC/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
