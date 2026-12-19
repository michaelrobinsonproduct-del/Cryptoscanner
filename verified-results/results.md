# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T14:47:37.477327+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50500073329
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72561f4f5bf48a107a155c48256cbde395f8b596 (atomic ledger/results publication)
**Ledger generation:** 4690 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.2688 | 110.612 | 97.555 | +8.55% | -0.27% | 2.44x | 4.9 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 4.175e-06 | 105.746 | 89.787 | +5.46% | +0.19% | 4.08x | 4.8 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0498487 | 91.143 | 76.814 | +4.09% | -0.13% | 5.32x | 0.0 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04901 | 87.535 | 73.757 | +6.66% | -0.24% | 2.57x | 6.1 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79729 | 85.692 | 79.448 | +3.54% | +0.10% | 1.57x | 0.6 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6061 | 85.005 | 72.546 | +2.62% | -0.51% | 3.98x | 1.7 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 374.31 | 84.709 | 83.208 | +4.56% | -0.05% | 1.18x | 7.5 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03836 | 81.375 | 90.000 | +6.91% | -0.03% | 0.15x | 7.8 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1561.41 | 79.719 | 76.602 | +3.09% | +0.03% | 1.30x | 0.1 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 60.29 | 78.778 | 85.719 | +4.51% | +0.07% | 0.27x | 1.7 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | WLD/USD | 0.2567 | 77.984 | 80.024 | +9.42% | -0.23% | 0.91x | 11.7 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | XBT/USD | 47329.7 | 77.631 | 79.950 | +3.57% | +0.24% | 0.65x | 0.0 | 2026-12-19T14:47:30.349791+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.555 | 178.2688 | -0.27% | 2.44x |
| 2 | NIGHT/USD | 90.000 | 0.03836 | -0.03% | 0.15x |
| 3 | PEPE/USD | 89.787 | 4.175e-06 | +0.19% | 4.08x |
| 4 | SOL/USD | 85.719 | 60.29 | +0.07% | 0.27x |
| 5 | XMR/USD | 83.208 | 374.31 | -0.05% | 1.18x |
| 6 | WLD/USD | 80.024 | 0.2567 | -0.23% | 0.91x |
| 7 | XBT/USD | 79.950 | 47329.7 | +0.24% | 0.65x |
| 8 | XRP/USD | 79.448 | 0.79729 | +0.10% | 1.57x |
| 9 | XDG/USD | 76.814 | 0.0498487 | -0.13% | 5.32x |
| 10 | ETH/USD | 76.602 | 1561.41 | +0.03% | 1.30x |
| 11 | SKY/USD | 73.757 | 0.04901 | -0.24% | 2.57x |
| 12 | SUI/USD | 72.546 | 0.6061 | -0.51% | 3.98x |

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

- Persisted scans: 4690; predictions: 46144; observations: 2834103.
- Matured sampled outcomes across 1/6/24/48h: 136246; gap abstentions: 44380. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50500073329 · **Generation:** 4690 · **Legacy run:** 50500073329
**Main quote time:** 2026-12-19T14:47:37.477327+00:00 · **Legacy report time:** 2026-12-19T14:48:12.435592+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 178.2688 | 110.61 | -0.27% | 2.44x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD ⭐ | 4.175e-06 | 105.75 | +0.19% | 4.08x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD | 0.0498487 | 91.14 | -0.13% | 5.32x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | SKY/USD | 0.04901 | 87.53 | -0.24% | 2.57x | STRONG 74/100 | HIGH 66/100 | Watch |
| 5 | XRP/USD ⭐ | 0.79729 | 85.69 | +0.10% | 1.57x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.6061 | 85.01 | -0.51% | 3.98x | STRONG 73/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD | 374.31 | 84.71 | -0.05% | 1.18x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 8 | NIGHT/USD | 0.03836 | 81.37 | -0.03% | 0.15x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD | 1561.41 | 79.72 | +0.03% | 1.30x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 60.29 | 78.78 | +0.07% | 0.27x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | WLD/USD | 0.2567 | 77.98 | -0.23% | 0.91x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 12 | XBT/USD | 47329.7 | 77.63 | +0.24% | 0.65x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.177e-06 | 98.39 | +0.19% | 4.08x | 11115 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79718 | 96.12 | +0.10% | 1.57x | 42150 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
