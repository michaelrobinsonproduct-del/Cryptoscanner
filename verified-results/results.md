# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T08:53:53.630238+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46844913502
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9bf783a8cc45f0c5fa59f99683c66490acaa01d5 (atomic ledger/results publication)
**Ledger generation:** 2708 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 151.44 | 83.224 | 75.044 | +5.61% | +0.28% | 1.68x | 5.9 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CT/USD | 0.1476 | 70.483 | 65.953 | +9.74% | +0.00% | 1.45x | 20.5 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | MON/USD | 0.00938 | 68.468 | 75.929 | +8.82% | -0.42% | 0.47x | 21.3 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | SUSHI/USD | 0.1536 | 62.526 | 56.753 | +4.63% | -0.13% | 1.64x | 13.0 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | TRX/USD | 0.291281 | 60.671 | 49.499 | +1.04% | -0.12% | 2.18x | 0.0 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 59992.9 | 53.127 | 59.177 | +0.60% | -0.17% | 0.48x | 0.0 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0594609 | 52.385 | 62.118 | +1.33% | -0.28% | 0.16x | 0.3 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XAUT/USD | 3612.6 | 51.915 | 37.067 | +0.65% | -0.03% | 10.10x | 0.6 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SOL/USD | 72.84 | 51.823 | 58.470 | +0.59% | -0.22% | 0.44x | 1.4 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1677.74 | 51.740 | 61.748 | +0.97% | -0.12% | 0.06x | 0.1 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.6734 | 48.329 | 59.225 | +0.91% | -0.31% | 0.07x | 1.5 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 8.95248 | 45.901 | 56.248 | +0.53% | -0.16% | 0.05x | 3.5 | 2026-12-02T08:53:44.935935+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 75.929 | 0.00938 | -0.42% | 0.47x |
| 2 | QNT/USD | 75.044 | 151.44 | +0.28% | 1.68x |
| 3 | CT/USD | 65.953 | 0.1476 | +0.00% | 1.45x |
| 4 | XDG/USD | 62.118 | 0.0594609 | -0.28% | 0.16x |
| 5 | ETH/USD | 61.748 | 1677.74 | -0.12% | 0.06x |
| 6 | SUI/USD | 59.225 | 0.6734 | -0.31% | 0.07x |
| 7 | XBT/USD | 59.177 | 59992.9 | -0.17% | 0.48x |
| 8 | SOL/USD | 58.470 | 72.84 | -0.22% | 0.44x |
| 9 | SUSHI/USD | 56.753 | 0.1536 | -0.13% | 1.64x |
| 10 | LINK/USD | 56.248 | 8.95248 | -0.16% | 0.05x |
| 11 | TRX/USD | 49.499 | 0.291281 | -0.12% | 2.18x |
| 12 | XAUT/USD | 37.067 | 3612.6 | -0.03% | 10.10x |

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

- Persisted scans: 2708; predictions: 24593; observations: 1641924.
- Matured sampled outcomes across 1/6/24/48h: 66912; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 291 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46844913502 · **Generation:** 2708 · **Legacy run:** 46844913502
**Main quote time:** 2026-12-02T08:53:53.630238+00:00 · **Legacy report time:** 2026-12-02T08:55:02.343476+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 151.44 | 83.22 | +0.28% | 1.68x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | CT/USD | 0.1476 | 70.48 | +0.00% | 1.45x | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |
| 3 | MON/USD | 0.00938 | 68.47 | -0.42% | 0.47x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 4 | SUSHI/USD ⭐ | 0.1536 | 62.53 | -0.13% | 1.64x | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 5 | TRX/USD | 0.291281 | 60.67 | -0.12% | 2.18x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 59992.9 | 53.13 | -0.17% | 0.48x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XDG/USD | 0.0594609 | 52.39 | -0.28% | 0.16x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XAUT/USD | 3612.6 | 51.91 | -0.03% | 10.10x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 9 | SOL/USD | 72.84 | 51.82 | -0.22% | 0.44x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ETH/USD | 1677.74 | 51.74 | -0.12% | 0.06x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.6734 | 48.33 | -0.31% | 0.07x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 8.95248 | 45.90 | -0.16% | 0.05x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 151.02 | 80.56 | +0.28% | 1.68x | 5965 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | SUSHI/USD ⭐ | 0.1536 | 56.21 | +0.26% | 1.15x | 758 | MODERATE 68/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** QNT/USD, SUSHI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
