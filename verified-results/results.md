# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T07:13:16.326190+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47769555162
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 826d30673ca80762a7df28c4cc56cf8ac318548e (atomic ledger/results publication)
**Ledger generation:** 3357 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48147.1 | 86.038 | 81.569 | +3.80% | -0.07% | 1.48x | 0.0 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.7971 | 85.202 | 80.139 | +3.63% | +0.53% | 1.24x | 0.5 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5979 | 83.402 | 67.648 | +1.93% | +0.15% | 2.90x | 1.7 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 24.987 | 81.861 | 87.937 | +6.48% | -0.01% | 0.40x | 10.4 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.662e-06 | 81.541 | 82.785 | +4.36% | +0.50% | 0.63x | 5.5 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 61.96 | 80.328 | 63.465 | +1.32% | +0.37% | 3.92x | 1.6 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1493.23 | 80.089 | 85.259 | +4.37% | +0.18% | 0.39x | 0.7 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XMR/USD | 308.72 | 78.637 | 76.209 | +3.52% | +0.72% | 0.88x | 6.8 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0502187 | 68.722 | 72.346 | +2.49% | +0.18% | 0.55x | 0.2 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.05011 | 65.991 | 53.177 | +0.46% | -0.44% | 7.69x | 6.0 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 11 | AKE/USD | 0.00051571 | 65.418 | 63.492 | +7.36% | -1.22% | 1.80x | 28.7 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | LTC/USD | 35.3 | 65.344 | 66.098 | +1.79% | +0.26% | 0.80x | 2.8 | 2026-12-07T07:13:07.469064+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 87.937 | 24.987 | -0.01% | 0.40x |
| 2 | ETH/USD | 85.259 | 1493.23 | +0.18% | 0.39x |
| 3 | PEPE/USD | 82.785 | 3.662e-06 | +0.50% | 0.63x |
| 4 | XBT/USD | 81.569 | 48147.1 | -0.07% | 1.48x |
| 5 | XRP/USD | 80.139 | 0.7971 | +0.53% | 1.24x |
| 6 | XMR/USD | 76.209 | 308.72 | +0.72% | 0.88x |
| 7 | XDG/USD | 72.346 | 0.0502187 | +0.18% | 0.55x |
| 8 | SUI/USD | 67.648 | 0.5979 | +0.15% | 2.90x |
| 9 | LTC/USD | 66.098 | 35.3 | +0.26% | 0.80x |
| 10 | AKE/USD | 63.492 | 0.00051571 | -1.22% | 1.80x |
| 11 | SOL/USD | 63.465 | 61.96 | +0.37% | 3.92x |
| 12 | HBAR/USD | 53.177 | 0.05011 | -0.44% | 7.69x |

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

- Persisted scans: 3357; predictions: 31208; observations: 2036120.
- Matured sampled outcomes across 1/6/24/48h: 88321; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47769555162 · **Generation:** 3357 · **Legacy run:** 47769555162
**Main quote time:** 2026-12-07T07:13:16.326190+00:00 · **Legacy report time:** 2026-12-07T07:13:58.248473+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48147.1 | 86.04 | -0.07% | 1.48x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD ⭐ | 0.7971 | 85.20 | +0.53% | 1.24x | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5979 | 83.40 | +0.15% | 2.90x | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 24.987 | 81.86 | -0.01% | 0.40x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 5 | PEPE/USD | 3.662e-06 | 81.54 | +0.50% | 0.63x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 61.96 | 80.33 | +0.37% | 3.92x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD | 1493.23 | 80.09 | +0.18% | 0.39x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | XMR/USD | 308.72 | 78.64 | +0.72% | 0.88x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0502187 | 68.72 | +0.18% | 0.55x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | HBAR/USD | 0.05011 | 65.99 | -0.44% | 7.69x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 11 | AKE/USD | 0.00051571 | 65.42 | -1.22% | 1.80x | WEAK 43/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | LTC/USD | 35.3 | 65.34 | +0.26% | 0.80x | MODERATE 63/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.79693 | 95.06 | +0.53% | 1.24x | 46189 | STRONG 93/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.04664 | 79.32 | +0.52% | 1.64x | 21362 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5967 | 74.00 | +0.15% | 2.90x | 11490 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | ZBCN/USD | 0.001422 | 70.26 | +0.49% | 1.34x | 3547 | MODERATE 65/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** XRP/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
