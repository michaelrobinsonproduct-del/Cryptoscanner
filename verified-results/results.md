# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T08:09:18.703307+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46378619580
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** fb0ee2769b9630c34ba0444f30251d9a0be3f163 (atomic ledger/results publication)
**Ledger generation:** 2418 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9867 | 74.798 | 61.050 | +1.10% | -0.25% | 6.84x | 3.3 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1663.04 | 73.531 | 58.566 | +0.51% | +0.09% | 2.45x | 0.1 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0579586 | 72.824 | 60.581 | +0.91% | +0.28% | 2.08x | 0.4 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.658 | 71.954 | 56.041 | +0.37% | +0.18% | 3.94x | 3.0 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 757.04 | 67.719 | 59.919 | +0.88% | -0.27% | 1.91x | 2.5 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.9439 | 60.848 | 59.538 | +0.66% | +0.19% | 1.03x | 0.1 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XLM/USD | 0.122361 | 59.605 | 47.443 | +0.28% | +0.41% | 2.01x | 3.1 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 71.72 | 58.418 | 58.229 | +0.56% | +0.20% | 0.92x | 1.4 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HYPE/USD | 67.02 | 56.934 | 65.620 | +1.73% | +0.00% | 0.13x | 3.0 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SPACE/USD | 0.005598 | 56.032 | 50.453 | +3.44% | -0.14% | 1.63x | 10.7 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.525e-06 | 53.809 | 54.271 | +1.56% | -0.20% | 1.05x | 2.8 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | DOT/USD | 0.6394 | 50.570 | 40.815 | +1.38% | +0.55% | 1.70x | 3.1 | 2026-11-30T08:09:11.022180+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 65.620 | 67.02 | +0.00% | 0.13x |
| 2 | NEAR/USD | 61.050 | 2.9867 | -0.25% | 6.84x |
| 3 | XDG/USD | 60.581 | 0.0579586 | +0.28% | 2.08x |
| 4 | ZEC/USD | 59.919 | 757.04 | -0.27% | 1.91x |
| 5 | XRP/USD | 59.538 | 0.9439 | +0.19% | 1.03x |
| 6 | ETH/USD | 58.566 | 1663.04 | +0.09% | 2.45x |
| 7 | SOL/USD | 58.229 | 71.72 | +0.20% | 0.92x |
| 8 | SUI/USD | 56.041 | 0.658 | +0.18% | 3.94x |
| 9 | PEPE/USD | 54.271 | 3.525e-06 | -0.20% | 1.05x |
| 10 | SPACE/USD | 50.453 | 0.005598 | -0.14% | 1.63x |
| 11 | XLM/USD | 47.443 | 0.122361 | +0.41% | 2.01x |
| 12 | DOT/USD | 40.815 | 0.6394 | +0.55% | 1.70x |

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

- Persisted scans: 2418; predictions: 21363; observations: 1464974.
- Matured sampled outcomes across 1/6/24/48h: 55090; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 184 (sampled only; not a success-rate estimate).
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

**Writer:** 46378619580 · **Generation:** 2418 · **Legacy run:** 46378619580
**Main quote time:** 2026-11-30T08:09:18.703307+00:00 · **Legacy report time:** 2026-11-30T08:10:08.424177+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.9867 | 74.80 | -0.25% | 6.84x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1663.04 | 73.53 | +0.09% | 2.45x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0579586 | 72.82 | +0.28% | 2.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD | 0.658 | 71.95 | +0.18% | 3.94x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 757.04 | 67.72 | -0.27% | 1.91x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.9439 | 60.85 | +0.19% | 1.03x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 7 | XLM/USD | 0.122361 | 59.60 | +0.41% | 2.01x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 71.72 | 58.42 | +0.20% | 0.92x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 9 | HYPE/USD | 67.02 | 56.93 | +0.00% | 0.13x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | SPACE/USD ⭐ | 0.005598 | 56.03 | -0.14% | 1.63x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 11 | PEPE/USD | 3.525e-06 | 53.81 | -0.20% | 1.05x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | DOT/USD ⭐ | 0.6394 | 50.57 | +0.55% | 1.70x | STRONG 80/100 | HIGH 60/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.005615 | 72.35 | +0.66% | 1.57x | 3946 | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 2 | FUN/USD | 0.01161 | 66.38 | +0.26% | 4.22x | 5292 | STRONG 88/100 | HIGH 60/100 | Watch |
| 3 | XDG/USD ⭐ | 0.057956 | 65.31 | +0.20% | 1.99x | 7953 | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | DOT/USD ⭐ | 0.6395 | 52.57 | +0.47% | 1.51x | 8292 | STRONG 81/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XDG/USD, SPACE/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
