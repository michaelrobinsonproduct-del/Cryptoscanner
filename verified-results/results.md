# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T16:37:21.358691+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47673869511
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** cbd144d7070ab6715d2d91dfe3090f2068e4edde (atomic ledger/results publication)
**Ledger generation:** 3269 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1455.07 | 117.363 | 99.966 | +9.58% | +0.48% | 4.18x | 0.1 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.0721 | 112.503 | 97.270 | +8.74% | +0.05% | 4.77x | 5.4 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6009 | 109.797 | 98.336 | +7.11% | +0.30% | 2.00x | 3.3 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 62.85 | 109.153 | 98.409 | +11.14% | +1.09% | 1.53x | 3.2 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NEAR/USD | 3.0072 | 109.039 | 95.016 | +6.76% | -0.20% | 3.84x | 10.0 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0496673 | 106.272 | 99.436 | +11.63% | +0.83% | 1.27x | 1.1 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78329 | 106.242 | 97.992 | +6.27% | +0.47% | 1.59x | 1.8 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | TAO/USD | 159.0778 | 104.979 | 94.493 | +10.37% | +0.21% | 1.94x | 11.0 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 9 | BNB/USD | 460.8 | 104.607 | 87.645 | +8.49% | +0.39% | 2.63x | 3.9 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XBT/USD | 46831.1 | 104.049 | 99.989 | +8.84% | +0.52% | 1.15x | 0.0 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 11 | HYPE/USD | 62.19 | 97.137 | 94.632 | +5.89% | +0.29% | 1.11x | 3.2 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ADA/USD | 0.130325 | 94.447 | 96.934 | +6.77% | +0.46% | 0.52x | 6.1 | 2026-12-06T16:37:12.645764+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46831.1 | +0.52% | 1.15x |
| 2 | ETH/USD | 99.966 | 1455.07 | +0.48% | 4.18x |
| 3 | XDG/USD | 99.436 | 0.0496673 | +0.83% | 1.27x |
| 4 | SOL/USD | 98.409 | 62.85 | +1.09% | 1.53x |
| 5 | SUI/USD | 98.336 | 0.6009 | +0.30% | 2.00x |
| 6 | XRP/USD | 97.992 | 0.78329 | +0.47% | 1.59x |
| 7 | UNI/USD | 97.270 | 4.0721 | +0.05% | 4.77x |
| 8 | ADA/USD | 96.934 | 0.130325 | +0.46% | 0.52x |
| 9 | NEAR/USD | 95.016 | 3.0072 | -0.20% | 3.84x |
| 10 | HYPE/USD | 94.632 | 62.19 | +0.29% | 1.11x |
| 11 | TAO/USD | 94.493 | 159.0778 | +0.21% | 1.94x |
| 12 | BNB/USD | 87.645 | 460.8 | +0.39% | 2.63x |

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

- Persisted scans: 3269; predictions: 30189; observations: 1982629.
- Matured sampled outcomes across 1/6/24/48h: 84793; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 559 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47673869511 · **Generation:** 3269 · **Legacy run:** 47673869511
**Main quote time:** 2026-12-06T16:37:21.358691+00:00 · **Legacy report time:** 2026-12-06T16:37:58.242338+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1455.07 | 117.36 | +0.48% | 4.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD | 4.0721 | 112.50 | +0.05% | 4.77x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6009 | 109.80 | +0.30% | 2.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 62.85 | 109.15 | +1.09% | 1.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NEAR/USD | 3.0072 | 109.04 | -0.20% | 3.84x | STRONG 80/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0496673 | 106.27 | +0.83% | 1.27x | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.78329 | 106.24 | +0.47% | 1.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | TAO/USD ⭐ | 159.0778 | 104.98 | +0.21% | 1.94x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 9 | BNB/USD ⭐ | 460.8 | 104.61 | +0.39% | 2.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | XBT/USD ⭐ | 46831.1 | 104.05 | +0.52% | 1.15x | STRONG 95/100 | HIGH 62/100 | Watch |
| 11 | HYPE/USD ⭐ | 62.19 | 97.14 | +0.29% | 1.11x | STRONG 94/100 | HIGH 62/100 | Watch |
| 12 | ADA/USD | 0.130325 | 94.45 | +0.46% | 0.52x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1454.81 | 100.00 | +0.48% | 4.18x | 70439 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 62.85 | 100.00 | +1.09% | 1.53x | 63795 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 46839 | 100.00 | +0.52% | 1.15x | 230547 | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0496461 | 100.00 | +0.83% | 1.27x | 19739 | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.7836 | 100.00 | +0.47% | 1.59x | 54852 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.601 | 98.23 | +0.30% | 2.00x | 16228 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | HYPE/USD ⭐ | 62.14 | 98.07 | +0.29% | 1.11x | 33924 | STRONG 94/100 | HIGH 62/100 | Watch |
| 8 | LINK/USD | 7.67643 | 97.61 | +0.20% | 6.02x | 15854 | STRONG 94/100 | HIGH 55/100 | Watch |
| 9 | BNB/USD ⭐ | 461.02 | 95.80 | +0.39% | 2.63x | 8915 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | TAO/USD ⭐ | 159.4513 | 89.41 | +0.21% | 1.94x | 14715 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, SUI/USD, SOL/USD, XDG/USD, XRP/USD, TAO/USD, BNB/USD, XBT/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
