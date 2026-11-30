# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T23:21:30.835387+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46535583957
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 13dadeabfb8dff39dff8d891cc9a7cc70333ee00 (atomic ledger/results publication)
**Ledger generation:** 2507 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.97 | 92.664 | 74.998 | +3.17% | +1.59% | 1.97x | 4.4 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.1094 | 91.972 | 89.547 | +5.26% | +1.05% | 0.72x | 4.5 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0593697 | 87.844 | 78.040 | +3.36% | +0.57% | 1.69x | 0.9 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SKY/USD | 0.04945 | 87.653 | 71.236 | +5.55% | +0.28% | 5.42x | 8.1 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | STRONG 99/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | XLM/USD | 0.124438 | 81.872 | 64.225 | +1.99% | +0.54% | 2.50x | 2.8 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | TRUMP/USD | 0.7528 | 79.212 | 69.239 | +6.18% | +0.94% | 1.53x | 18.7 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.6691 | 77.116 | 67.919 | +2.06% | +0.62% | 1.61x | 3.0 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SPACE/USD | 0.006044 | 74.708 | 71.992 | +11.68% | +0.87% | 0.84x | 10.0 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002781 | 74.196 | 73.045 | +4.47% | +1.13% | 0.55x | 3.6 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 72.29 | 71.008 | 63.829 | +1.36% | +0.51% | 1.46x | 1.4 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1668.34 | 61.531 | 60.809 | +0.83% | +0.35% | 0.90x | 0.1 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 12 | LTC/USD | 43.99 | 57.647 | 60.125 | +0.89% | +0.50% | 0.50x | 2.3 | 2026-11-30T23:21:24.173737+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 89.547 | 3.1094 | +1.05% | 0.72x |
| 2 | XDG/USD | 78.040 | 0.0593697 | +0.57% | 1.69x |
| 3 | HYPE/USD | 74.998 | 67.97 | +1.59% | 1.97x |
| 4 | PUMP/USD | 73.045 | 0.002781 | +1.13% | 0.55x |
| 5 | SPACE/USD | 71.992 | 0.006044 | +0.87% | 0.84x |
| 6 | SKY/USD | 71.236 | 0.04945 | +0.28% | 5.42x |
| 7 | TRUMP/USD | 69.239 | 0.7528 | +0.94% | 1.53x |
| 8 | SUI/USD | 67.919 | 0.6691 | +0.62% | 1.61x |
| 9 | XLM/USD | 64.225 | 0.124438 | +0.54% | 2.50x |
| 10 | SOL/USD | 63.829 | 72.29 | +0.51% | 1.46x |
| 11 | ETH/USD | 60.809 | 1668.34 | +0.35% | 0.90x |
| 12 | LTC/USD | 60.125 | 43.99 | +0.50% | 0.50x |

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

- Persisted scans: 2507; predictions: 22380; observations: 1519218.
- Matured sampled outcomes across 1/6/24/48h: 58520; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46535583957 · **Generation:** 2507 · **Legacy run:** 46535583957
**Main quote time:** 2026-11-30T23:21:30.835387+00:00 · **Legacy report time:** 2026-11-30T23:22:26.139027+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67.97 | 92.66 | +1.59% | 1.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 3.1094 | 91.97 | +1.05% | 0.72x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0593697 | 87.84 | +0.57% | 1.69x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | SKY/USD ⭐ | 0.04945 | 87.65 | +0.28% | 5.42x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | XLM/USD | 0.124438 | 81.87 | +0.54% | 2.50x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 6 | TRUMP/USD ⭐ | 0.7528 | 79.21 | +0.94% | 1.53x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 7 | SUI/USD | 0.6691 | 77.12 | +0.62% | 1.61x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 8 | SPACE/USD | 0.006044 | 74.71 | +0.87% | 0.84x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 9 | PUMP/USD | 0.002781 | 74.20 | +1.13% | 0.55x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 72.29 | 71.01 | +0.51% | 1.46x | STRONG 81/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1668.34 | 61.53 | +0.35% | 0.90x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 12 | LTC/USD | 43.99 | 57.65 | +0.50% | 0.50x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0593044 | 95.44 | +0.57% | 1.69x | 7496 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 67.87 | 93.95 | +1.59% | 1.97x | 21849 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 840.6 | 91.86 | +2.15% | 1.10x | 29295 | STRONG 76/100 | HIGH 68/100 | Watch |
| 4 | AVAX/USD | 6.583 | 88.23 | +0.47% | 7.64x | 5658 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD | 3.583e-06 | 83.00 | +0.84% | 3.77x | 5617 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 6 | SKY/USD ⭐ | 0.04939 | 82.71 | +0.28% | 5.42x | 6761 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 7 | TRUMP/USD ⭐ | 0.7503 | 82.45 | +0.94% | 1.53x | 4397 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 8 | AAVE/USD | 95.15 | 81.46 | +0.52% | 1.59x | 3682 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 9 | RE/USD | 0.22114 | 79.68 | +0.38% | 2.46x | 5577 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 10 | UNI/USD | 4.8273 | 77.92 | +0.98% | 1.61x | 4745 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, XDG/USD, SKY/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
