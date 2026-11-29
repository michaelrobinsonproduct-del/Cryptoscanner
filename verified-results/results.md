# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T23:54:03.869456+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46325385750
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 91df9d45f9fe08cad7b68ca56a6bd42a738c566a (atomic ledger/results publication)
**Ledger generation:** 2370 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 748.48 | 100.240 | 80.459 | +4.07% | +0.96% | 2.98x | 6.0 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 65.69 | 97.025 | 87.386 | +4.74% | +1.49% | 1.22x | 1.5 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002667 | 86.444 | 67.756 | +5.04% | +0.91% | 2.41x | 7.5 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | STRONG 98/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | ZRO/USD | 1.133 | 72.567 | 68.893 | +6.89% | +0.90% | 0.92x | 26.5 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | DRV/USD | 0.37 | 70.028 | 72.956 | +6.98% | +0.51% | 0.45x | 11.9 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | TAO/USD | 185.2537 | 65.200 | 64.653 | +1.90% | +0.34% | 0.88x | 7.2 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 59930.6 | 65.136 | 62.159 | +1.02% | +0.11% | 1.24x | 0.0 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 71.29 | 64.935 | 62.344 | +1.15% | +0.31% | 1.10x | 1.4 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.05402 | 59.249 | 69.374 | +2.58% | -0.61% | 0.29x | 7.4 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1653.87 | 57.221 | 57.807 | +0.47% | +0.12% | 0.88x | 1.0 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0574051 | 55.623 | 61.487 | +1.23% | +0.32% | 0.25x | 0.9 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DCR/USD | 10.379 | 50.987 | 35.891 | +1.05% | +0.02% | 3.34x | 4.8 | 2026-11-29T23:53:55.441150+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 87.386 | 65.69 | +1.49% | 1.22x |
| 2 | ZEC/USD | 80.459 | 748.48 | +0.96% | 2.98x |
| 3 | DRV/USD | 72.956 | 0.37 | +0.51% | 0.45x |
| 4 | NIGHT/USD | 69.374 | 0.05402 | -0.61% | 0.29x |
| 5 | ZRO/USD | 68.893 | 1.133 | +0.90% | 0.92x |
| 6 | PUMP/USD | 67.756 | 0.002667 | +0.91% | 2.41x |
| 7 | TAO/USD | 64.653 | 185.2537 | +0.34% | 0.88x |
| 8 | SOL/USD | 62.344 | 71.29 | +0.31% | 1.10x |
| 9 | XBT/USD | 62.159 | 59930.6 | +0.11% | 1.24x |
| 10 | XDG/USD | 61.487 | 0.0574051 | +0.32% | 0.25x |
| 11 | ETH/USD | 57.807 | 1653.87 | +0.12% | 0.88x |
| 12 | DCR/USD | 35.891 | 10.379 | +0.02% | 3.34x |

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

- Persisted scans: 2370; predictions: 20822; observations: 1435744.
- Matured sampled outcomes across 1/6/24/48h: 53233; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 176 (sampled only; not a success-rate estimate).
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

**Writer:** 46325385750 · **Generation:** 2370 · **Legacy run:** 46325385750
**Main quote time:** 2026-11-29T23:54:03.869456+00:00 · **Legacy report time:** 2026-11-29T23:54:57.034000+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 748.48 | 100.24 | +0.96% | 2.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 65.69 | 97.03 | +1.49% | 1.22x | STRONG 94/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002667 | 86.44 | +0.91% | 2.41x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | ZRO/USD | 1.133 | 72.57 | +0.90% | 0.92x | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 5 | DRV/USD | 0.37 | 70.03 | +0.51% | 0.45x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 6 | TAO/USD | 185.2537 | 65.20 | +0.34% | 0.88x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD ⭐ | 59930.6 | 65.14 | +0.11% | 1.24x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 71.29 | 64.94 | +0.31% | 1.10x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 9 | NIGHT/USD | 0.05402 | 59.25 | -0.61% | 0.29x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1653.87 | 57.22 | +0.12% | 0.88x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD | 0.0574051 | 55.62 | +0.32% | 0.25x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | DCR/USD | 10.379 | 50.99 | +0.02% | 3.34x | STRONG 70/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.59 | 100.00 | +1.49% | 1.22x | 19896 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 748.48 | 100.00 | +0.96% | 2.98x | 22650 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.002667 | 89.61 | +0.91% | 2.41x | 3621 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | FUN/USD | 0.01135 | 82.15 | +0.89% | 3.36x | 5108 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 5 | PEPE/USD | 3.47e-06 | 76.80 | +0.20% | 1.65x | 7684 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 59919.2 | 65.32 | +0.11% | 1.24x | 137378 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, HYPE/USD, PUMP/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
