# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T06:37:05.404432+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49992403885
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2b5afb5e0959c488c0bb50ada53dd96e02c9f9ca (atomic ledger/results publication)
**Ledger generation:** 4466 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1091 | 106.710 | 90.325 | +6.65% | +0.46% | 2.41x | 9.2 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 55.76 | 90.904 | 74.916 | +2.97% | +0.20% | 3.27x | 1.8 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 665.55 | 90.180 | 69.329 | +2.12% | +1.17% | 5.59x | 1.1 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | AAVE/USD | 92.27 | 90.178 | 86.981 | +6.92% | +1.94% | 0.35x | 7.6 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 65.43 | 90.057 | 75.057 | +2.97% | +0.00% | 3.72x | 1.5 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | LINK/USD | 7.3696 | 90.039 | 95.101 | +5.95% | +0.06% | 0.46x | 3.0 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.829e-06 | 82.949 | 90.078 | +5.39% | -0.08% | 0.33x | 2.6 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TAO/USD | 157.747 | 82.649 | 81.869 | +4.32% | +0.68% | 0.74x | 5.7 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.74923 | 80.118 | 70.696 | +2.25% | +0.04% | 1.92x | 0.1 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XLM/USD | 0.117081 | 79.942 | 75.496 | +3.23% | +0.29% | 1.30x | 4.2 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1403.1 | 79.915 | 77.781 | +3.26% | +0.03% | 1.20x | 0.1 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 12 | FARTCOIN/USD | 0.06818 | 79.457 | 77.117 | +8.48% | +1.24% | 0.61x | 17.6 | 2026-12-17T06:36:56.797994+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 95.101 | 7.3696 | +0.06% | 0.46x |
| 2 | ENA/USD | 90.325 | 0.1091 | +0.46% | 2.41x |
| 3 | PEPE/USD | 90.078 | 3.829e-06 | -0.08% | 0.33x |
| 4 | AAVE/USD | 86.981 | 92.27 | +1.94% | 0.35x |
| 5 | TAO/USD | 81.869 | 157.747 | +0.68% | 0.74x |
| 6 | ETH/USD | 77.781 | 1403.1 | +0.03% | 1.20x |
| 7 | FARTCOIN/USD | 77.117 | 0.06818 | +1.24% | 0.61x |
| 8 | XLM/USD | 75.496 | 0.117081 | +0.29% | 1.30x |
| 9 | HYPE/USD | 75.057 | 65.43 | +0.00% | 3.72x |
| 10 | SOL/USD | 74.916 | 55.76 | +0.20% | 3.27x |
| 11 | XRP/USD | 70.696 | 0.74923 | +0.04% | 1.92x |
| 12 | ZEC/USD | 69.329 | 665.55 | +1.17% | 5.59x |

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

- Persisted scans: 4466; predictions: 43464; observations: 2699719.
- Matured sampled outcomes across 1/6/24/48h: 128088; gap abstentions: 40848. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49992403885 · **Generation:** 4466 · **Legacy run:** 49992403885
**Main quote time:** 2026-12-17T06:37:05.404432+00:00 · **Legacy report time:** 2026-12-17T06:37:34.398284+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1091 | 106.71 | +0.46% | 2.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 55.76 | 90.90 | +0.20% | 3.27x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 665.55 | 90.18 | +1.17% | 5.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | AAVE/USD | 92.27 | 90.18 | +1.94% | 0.35x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 65.43 | 90.06 | +0.00% | 3.72x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | LINK/USD | 7.3696 | 90.04 | +0.06% | 0.46x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEPE/USD | 3.829e-06 | 82.95 | -0.08% | 0.33x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 8 | TAO/USD | 157.747 | 82.65 | +0.68% | 0.74x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.74923 | 80.12 | +0.04% | 1.92x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | XLM/USD ⭐ | 0.117081 | 79.94 | +0.29% | 1.30x | STRONG 85/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1403.1 | 79.91 | +0.03% | 1.20x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 12 | FARTCOIN/USD | 0.06818 | 79.46 | +1.24% | 0.61x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 55.8 | 93.57 | +0.20% | 3.27x | 30344 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD ⭐ | 0.117106 | 89.30 | +0.29% | 1.30x | 9416 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1091 | 88.96 | +0.46% | 2.41x | 6130 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ENA/USD, SOL/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
