# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T10:47:00.338493+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47640059914
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 329d2f9e29cf9451b9ea7b8b256a54c0007a2dde (atomic ledger/results publication)
**Ledger generation:** 3233 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1408.18 | 110.457 | 97.290 | +6.05% | -0.16% | 2.39x | 0.1 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | BCH/USD | 172.64 | 106.487 | 88.725 | +9.36% | +0.55% | 2.69x | 7.5 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AAVE/USD | 81.04 | 105.528 | 84.594 | +6.25% | +1.19% | 8.74x | 7.4 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 59.61 | 103.291 | 92.039 | +5.41% | -0.28% | 2.27x | 1.7 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 151.5486 | 102.298 | 88.018 | +5.15% | -0.14% | 3.20x | 6.0 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 61.77 | 101.799 | 88.805 | +5.18% | -0.16% | 2.38x | 4.9 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ARB/USD | 0.1079 | 100.816 | 88.670 | +6.52% | +0.84% | 1.79x | 9.3 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | UNI/USD | 3.9133 | 99.297 | 84.323 | +4.50% | -0.01% | 2.94x | 4.3 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04486 | 98.282 | 79.223 | +3.99% | +0.81% | 2.92x | 2.2 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | INJ/USD | 5.243 | 97.909 | 96.185 | +7.46% | +0.40% | 0.97x | 7.6 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0466134 | 88.934 | 86.046 | +4.77% | +0.09% | 1.24x | 4.7 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.192e-06 | 86.863 | 87.532 | +6.19% | -0.06% | 0.96x | 12.6 | 2026-12-06T10:46:53.495747+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 97.290 | 1408.18 | -0.16% | 2.39x |
| 2 | INJ/USD | 96.185 | 5.243 | +0.40% | 0.97x |
| 3 | SOL/USD | 92.039 | 59.61 | -0.28% | 2.27x |
| 4 | HYPE/USD | 88.805 | 61.77 | -0.16% | 2.38x |
| 5 | BCH/USD | 88.725 | 172.64 | +0.55% | 2.69x |
| 6 | ARB/USD | 88.670 | 0.1079 | +0.84% | 1.79x |
| 7 | TAO/USD | 88.018 | 151.5486 | -0.14% | 3.20x |
| 8 | PEPE/USD | 87.532 | 3.192e-06 | -0.06% | 0.96x |
| 9 | XDG/USD | 86.046 | 0.0466134 | +0.09% | 1.24x |
| 10 | AAVE/USD | 84.594 | 81.04 | +1.19% | 8.74x |
| 11 | UNI/USD | 84.323 | 3.9133 | -0.01% | 2.94x |
| 12 | NIGHT/USD | 79.223 | 0.04486 | +0.81% | 2.92x |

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

- Persisted scans: 3233; predictions: 29757; observations: 1960777.
- Matured sampled outcomes across 1/6/24/48h: 83439; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 517 (sampled only; not a success-rate estimate).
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

**Writer:** 47640059914 · **Generation:** 3233 · **Legacy run:** 47640059914
**Main quote time:** 2026-12-06T10:47:00.338493+00:00 · **Legacy report time:** 2026-12-06T10:47:32.636731+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1408.18 | 110.46 | -0.16% | 2.39x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | BCH/USD ⭐ | 172.64 | 106.49 | +0.55% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD ⭐ | 81.04 | 105.53 | +1.19% | 8.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD | 59.61 | 103.29 | -0.28% | 2.27x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 151.5486 | 102.30 | -0.14% | 3.20x | STRONG 80/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 61.77 | 101.80 | -0.16% | 2.38x | STRONG 80/100 | HIGH 61/100 | Watch |
| 7 | ARB/USD ⭐ | 0.1079 | 100.82 | +0.84% | 1.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | UNI/USD | 3.9133 | 99.30 | -0.01% | 2.94x | STRONG 80/100 | HIGH 61/100 | Watch |
| 9 | NIGHT/USD ⭐ | 0.04486 | 98.28 | +0.81% | 2.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | INJ/USD | 5.243 | 97.91 | +0.40% | 0.97x | STRONG 79/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD ⭐ | 0.0466134 | 88.93 | +0.09% | 1.24x | STRONG 79/100 | HIGH 62/100 | Watch |
| 12 | PEPE/USD | 3.192e-06 | 86.86 | -0.06% | 0.96x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 172.62 | 100.00 | +0.55% | 2.69x | 8444 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04504 | 100.00 | +0.81% | 2.92x | 35856 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0466398 | 100.00 | +0.09% | 1.24x | 23871 | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | AAVE/USD ⭐ | 81.17 | 92.96 | +1.19% | 8.74x | 9065 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ARB/USD ⭐ | 0.1083 | 86.73 | +0.84% | 1.79x | 5409 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 6 | KAS/USD | 0.0234 | 77.36 | +0.26% | 1.03x | 9393 | MODERATE 69/100 | HIGH 68/100 | Watch |

**Same-run overlap:** BCH/USD, AAVE/USD, ARB/USD, NIGHT/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
