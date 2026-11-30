# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T22:01:19.639890+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46522455787
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** bf44c413bfea15cd8a654fdecdeb59250991f480 (atomic ledger/results publication)
**Ledger generation:** 2499 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 791.39 | 113.701 | 90.877 | +5.46% | +1.56% | 3.21x | 4.7 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.9987 | 69.684 | 63.566 | +1.51% | +0.49% | 1.36x | 4.0 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.08048 | 62.722 | 71.254 | +11.38% | -0.45% | 0.37x | 18.7 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | RE/USD | 0.21968 | 59.161 | 68.294 | +10.70% | -0.13% | 0.15x | 22.1 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | XLM/USD | 0.122511 | 57.603 | 53.194 | +0.41% | +0.29% | 1.29x | 2.3 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0582476 | 56.260 | 62.509 | +1.41% | +0.34% | 0.20x | 0.4 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6573 | 53.879 | 56.054 | +0.26% | +0.47% | 0.55x | 1.5 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | AAVE/USD | 94.11 | 45.117 | 53.531 | +2.73% | +0.07% | 0.12x | 4.3 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | ADA/USD | 0.144658 | 44.506 | 46.655 | +0.37% | +0.34% | 0.62x | 5.3 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.509e-06 | 41.948 | 47.088 | +1.09% | +0.40% | 0.29x | 2.9 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.645 | 41.565 | 46.902 | +2.27% | +0.23% | 0.35x | 4.7 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | WLD/USD | 0.2425 | 22.902 | 29.008 | +0.50% | +0.54% | 0.12x | 12.4 | 2026-11-30T22:01:11.277204+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 90.877 | 791.39 | +1.56% | 3.21x |
| 2 | USELESS/USD | 71.254 | 0.08048 | -0.45% | 0.37x |
| 3 | RE/USD | 68.294 | 0.21968 | -0.13% | 0.15x |
| 4 | NEAR/USD | 63.566 | 2.9987 | +0.49% | 1.36x |
| 5 | XDG/USD | 62.509 | 0.0582476 | +0.34% | 0.20x |
| 6 | SUI/USD | 56.054 | 0.6573 | +0.47% | 0.55x |
| 7 | AAVE/USD | 53.531 | 94.11 | +0.07% | 0.12x |
| 8 | XLM/USD | 53.194 | 0.122511 | +0.29% | 1.29x |
| 9 | PEPE/USD | 47.088 | 3.509e-06 | +0.40% | 0.29x |
| 10 | DOT/USD | 46.902 | 0.645 | +0.23% | 0.35x |
| 11 | ADA/USD | 46.655 | 0.144658 | +0.34% | 0.62x |
| 12 | WLD/USD | 29.008 | 0.2425 | +0.54% | 0.12x |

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

- Persisted scans: 2499; predictions: 22284; observations: 1514338.
- Matured sampled outcomes across 1/6/24/48h: 58205; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46522455787 · **Generation:** 2499 · **Legacy run:** 46522455787
**Main quote time:** 2026-11-30T22:01:19.639890+00:00 · **Legacy report time:** 2026-11-30T22:02:13.648559+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 791.39 | 113.70 | +1.56% | 3.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9987 | 69.68 | +0.49% | 1.36x | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | USELESS/USD | 0.08048 | 62.72 | -0.45% | 0.37x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 4 | RE/USD | 0.21968 | 59.16 | -0.13% | 0.15x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 5 | XLM/USD | 0.122511 | 57.60 | +0.29% | 1.29x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0582476 | 56.26 | +0.34% | 0.20x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD | 0.6573 | 53.88 | +0.47% | 0.55x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | AAVE/USD | 94.11 | 45.12 | +0.07% | 0.12x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 9 | ADA/USD | 0.144658 | 44.51 | +0.34% | 0.62x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEPE/USD | 3.509e-06 | 41.95 | +0.40% | 0.29x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.645 | 41.56 | +0.23% | 0.35x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |
| 12 | WLD/USD | 0.2425 | 22.90 | +0.54% | 0.12x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 793.82 | 97.69 | +1.56% | 3.21x | 25204 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.0002 | 63.67 | +0.49% | 1.36x | 11864 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | DRV/USD | 0.38071 | 60.88 | +1.48% | 1.16x | 5358 | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ZEC/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
