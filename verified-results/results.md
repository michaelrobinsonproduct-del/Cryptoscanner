# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T13:31:04.274650+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50063236918
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 86ec90637b594aa224f8635de50681e202ed1bcb (atomic ledger/results publication)
**Ledger generation:** 4495 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1436.8 | 109.611 | 95.142 | +5.74% | -0.11% | 5.57x | 0.1 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ADA/USD | 0.128521 | 104.886 | 96.227 | +6.70% | -0.57% | 2.15x | 7.5 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0344 | 104.746 | 89.019 | +5.81% | +0.15% | 2.61x | 8.7 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 56.9 | 103.969 | 89.671 | +5.08% | -0.14% | 3.14x | 1.8 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.824e-06 | 103.502 | 89.181 | +5.26% | -0.13% | 2.50x | 5.2 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VVV/USD | 26.302 | 103.500 | 86.409 | +6.38% | +0.42% | 3.33x | 11.4 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.557 | 97.195 | 93.193 | +5.71% | -0.34% | 1.57x | 3.6 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TAO/USD | 159.6655 | 89.255 | 90.101 | +5.59% | -0.28% | 1.06x | 8.0 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XLM/USD | 0.11952 | 89.183 | 90.174 | +5.38% | +0.07% | 0.86x | 4.9 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.7647 | 89.034 | 85.084 | +4.36% | -0.34% | 1.56x | 0.9 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LINK/USD | 7.44446 | 85.669 | 96.256 | +7.02% | -0.34% | 0.11x | 7.5 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ENA/USD | 0.113 | 80.741 | 87.608 | +10.46% | +0.09% | 0.27x | 17.7 | 2026-12-17T13:30:55.371535+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 96.256 | 7.44446 | -0.34% | 0.11x |
| 2 | ADA/USD | 96.227 | 0.128521 | -0.57% | 2.15x |
| 3 | ETH/USD | 95.142 | 1436.8 | -0.11% | 5.57x |
| 4 | SUI/USD | 93.193 | 0.557 | -0.34% | 1.57x |
| 5 | XLM/USD | 90.174 | 0.11952 | +0.07% | 0.86x |
| 6 | TAO/USD | 90.101 | 159.6655 | -0.28% | 1.06x |
| 7 | SOL/USD | 89.671 | 56.9 | -0.14% | 3.14x |
| 8 | PEPE/USD | 89.181 | 3.824e-06 | -0.13% | 2.50x |
| 9 | NIGHT/USD | 89.019 | 0.0344 | +0.15% | 2.61x |
| 10 | ENA/USD | 87.608 | 0.113 | +0.09% | 0.27x |
| 11 | VVV/USD | 86.409 | 26.302 | +0.42% | 3.33x |
| 12 | XRP/USD | 85.084 | 0.7647 | -0.34% | 1.56x |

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

- Persisted scans: 4495; predictions: 43812; observations: 2717061.
- Matured sampled outcomes across 1/6/24/48h: 129483; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50063236918 · **Generation:** 4495 · **Legacy run:** 50063236918
**Main quote time:** 2026-12-17T13:31:04.274650+00:00 · **Legacy report time:** 2026-12-17T13:31:36.598645+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1436.8 | 109.61 | -0.11% | 5.57x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ADA/USD | 0.128521 | 104.89 | -0.57% | 2.15x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.0344 | 104.75 | +0.15% | 2.61x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD | 56.9 | 103.97 | -0.14% | 3.14x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | PEPE/USD | 3.824e-06 | 103.50 | -0.13% | 2.50x | STRONG 80/100 | HIGH 61/100 | Watch |
| 6 | VVV/USD | 26.302 | 103.50 | +0.42% | 3.33x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 7 | SUI/USD | 0.557 | 97.19 | -0.34% | 1.57x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | TAO/USD | 159.6655 | 89.25 | -0.28% | 1.06x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 9 | XLM/USD | 0.11952 | 89.18 | +0.07% | 0.86x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.7647 | 89.03 | -0.34% | 1.56x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | LINK/USD | 7.44446 | 85.67 | -0.34% | 0.11x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 12 | ENA/USD | 0.113 | 80.74 | +0.09% | 0.27x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0344 | 90.50 | +0.15% | 2.61x | 22487 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD | 0.002525 | 84.79 | +0.20% | 1.12x | 4844 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
