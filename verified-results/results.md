# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T22:02:31.209676+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47573823131
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** cf3a4afb9fc56e9f863f1fefe8cecd322a6ef089 (atomic ledger/results publication)
**Ledger generation:** 3170 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.004e-06 | 98.543 | 96.675 | +8.02% | +0.47% | 0.95x | 6.6 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 2 | VVV/USD | 23.763 | 92.883 | 96.221 | +9.92% | -0.61% | 0.97x | 7.6 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XLM/USD | 0.110772 | 89.326 | 97.791 | +6.78% | +0.04% | 0.13x | 4.4 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.06843 | 84.149 | 88.532 | +6.01% | -0.52% | 0.82x | 7.3 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.07471 | 83.301 | 69.835 | +9.16% | -0.31% | 3.35x | 29.6 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | BILL/USD | 0.003502 | 83.247 | 71.509 | +10.13% | -0.65% | 3.74x | 11.4 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7516 | 80.095 | 75.037 | +9.05% | -0.50% | 1.76x | 12.0 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | PI/USD | 0.04796 | 75.794 | 64.111 | +5.36% | +0.15% | 2.10x | 8.3 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 9 | SKY/USD | 0.04444 | 73.263 | 73.279 | +11.10% | -0.85% | 1.42x | 13.5 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | ADA/USD | 0.122162 | 70.435 | 56.946 | +0.65% | -0.17% | 2.43x | 5.2 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5634 | 69.734 | 64.079 | +1.55% | -0.55% | 1.84x | 3.5 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ENA/USD | 0.0886 | 67.588 | 73.386 | +4.24% | -1.12% | 0.98x | 22.5 | 2026-12-05T22:02:23.170883+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 97.791 | 0.110772 | +0.04% | 0.13x |
| 2 | PEPE/USD | 96.675 | 3.004e-06 | +0.47% | 0.95x |
| 3 | VVV/USD | 96.221 | 23.763 | -0.61% | 0.97x |
| 4 | CC/USD | 88.532 | 0.06843 | -0.52% | 0.82x |
| 5 | TRUMP/USD | 75.037 | 0.7516 | -0.50% | 1.76x |
| 6 | ENA/USD | 73.386 | 0.0886 | -1.12% | 0.98x |
| 7 | SKY/USD | 73.279 | 0.04444 | -0.85% | 1.42x |
| 8 | BILL/USD | 71.509 | 0.003502 | -0.65% | 3.74x |
| 9 | USELESS/USD | 69.835 | 0.07471 | -0.31% | 3.35x |
| 10 | PI/USD | 64.111 | 0.04796 | +0.15% | 2.10x |
| 11 | SUI/USD | 64.079 | 0.5634 | -0.55% | 1.84x |
| 12 | ADA/USD | 56.946 | 0.122162 | -0.17% | 2.43x |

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

- Persisted scans: 3170; predictions: 29002; observations: 1922536.
- Matured sampled outcomes across 1/6/24/48h: 80728; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 434 (sampled only; not a success-rate estimate).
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

**Writer:** 47573823131 · **Generation:** 3170 · **Legacy run:** 47573823131
**Main quote time:** 2026-12-05T22:02:31.209676+00:00 · **Legacy report time:** 2026-12-05T22:02:57.220226+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.004e-06 | 98.54 | +0.47% | 0.95x | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD | 23.763 | 92.88 | -0.61% | 0.97x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 3 | XLM/USD | 0.110772 | 89.33 | +0.04% | 0.13x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD | 0.06843 | 84.15 | -0.52% | 0.82x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | USELESS/USD | 0.07471 | 83.30 | -0.31% | 3.35x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 6 | BILL/USD | 0.003502 | 83.25 | -0.65% | 3.74x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 7 | TRUMP/USD | 0.7516 | 80.09 | -0.50% | 1.76x | MODERATE 55/100 | VERY_HIGH 72/100 | Watch |
| 8 | PI/USD | 0.04796 | 75.79 | +0.15% | 2.10x | STRONG 83/100 | HIGH 67/100 | Watch |
| 9 | SKY/USD | 0.04444 | 73.26 | -0.85% | 1.42x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 10 | ADA/USD | 0.122162 | 70.44 | -0.17% | 2.43x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | SUI/USD | 0.5634 | 69.73 | -0.55% | 1.84x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 12 | ENA/USD | 0.0886 | 67.59 | -1.12% | 0.98x | WEAK 29/100 | VERY_HIGH 84/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD | 0.05004 | 100.00 | +1.57% | 3.62x | 36166 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
