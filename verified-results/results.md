# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T11:13:22.723290+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46868405941
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** cd36d37069a8d262101a3284e2c944bb398a3338 (atomic ledger/results publication)
**Ledger generation:** 2720 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02792 | 86.120 | 77.121 | +11.64% | +1.56% | 1.12x | 39.5 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | MON/USD | 0.00942 | 74.491 | 77.227 | +9.28% | +0.00% | 0.73x | 21.3 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6703 | 72.074 | 54.972 | +0.45% | +0.42% | 11.47x | 1.5 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 8.93598 | 71.166 | 54.554 | +0.34% | +0.32% | 10.11x | 2.6 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | QNT/USD | 148.55 | 59.930 | 61.129 | +3.59% | +0.47% | 0.65x | 5.4 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.468e-06 | 59.221 | 40.440 | +0.35% | +0.76% | 2.80x | 8.7 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 3.1264 | 58.694 | 67.327 | +10.15% | -0.42% | 0.35x | 37.5 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0589718 | 56.366 | 54.185 | +0.50% | +0.19% | 1.12x | 2.4 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1669.74 | 54.634 | 57.540 | +0.49% | +0.33% | 0.54x | 1.7 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.293349 | 48.577 | 51.438 | +1.76% | -0.05% | 0.74x | 0.0 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SPX/USD | 0.2777 | 44.491 | 26.955 | +0.43% | +0.51% | 94.55x | 14.4 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | ICNT/USD | 0.2899 | 35.920 | 47.748 | +4.28% | -0.82% | 0.23x | 31.2 | 2026-12-02T11:13:16.278285+00:00 | Not calibrated | WEAK 13/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.227 | 0.00942 | +0.00% | 0.73x |
| 2 | FIGHT/USD | 77.121 | 0.02792 | +1.56% | 1.12x |
| 3 | PIEVERSE/USD | 67.327 | 3.1264 | -0.42% | 0.35x |
| 4 | QNT/USD | 61.129 | 148.55 | +0.47% | 0.65x |
| 5 | ETH/USD | 57.540 | 1669.74 | +0.33% | 0.54x |
| 6 | SUI/USD | 54.972 | 0.6703 | +0.42% | 11.47x |
| 7 | LINK/USD | 54.554 | 8.93598 | +0.32% | 10.11x |
| 8 | XDG/USD | 54.185 | 0.0589718 | +0.19% | 1.12x |
| 9 | TRX/USD | 51.438 | 0.293349 | -0.05% | 0.74x |
| 10 | ICNT/USD | 47.748 | 0.2899 | -0.82% | 0.23x |
| 11 | PEPE/USD | 40.440 | 3.468e-06 | +0.76% | 2.80x |
| 12 | SPX/USD | 26.955 | 0.2777 | +0.51% | 94.55x |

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

- Persisted scans: 2720; predictions: 24706; observations: 1649256.
- Matured sampled outcomes across 1/6/24/48h: 67523; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 303 (sampled only; not a success-rate estimate).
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

**Writer:** 46868405941 · **Generation:** 2720 · **Legacy run:** 46868405941
**Main quote time:** 2026-12-02T11:13:22.723290+00:00 · **Legacy report time:** 2026-12-02T11:14:34.756083+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02792 | 86.12 | +1.56% | 1.12x | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 2 | MON/USD | 0.00942 | 74.49 | +0.00% | 0.73x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6703 | 72.07 | +0.42% | 11.47x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 8.93598 | 71.17 | +0.32% | 10.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD | 148.55 | 59.93 | +0.47% | 0.65x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEPE/USD | 3.468e-06 | 59.22 | +0.76% | 2.80x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | PIEVERSE/USD | 3.1264 | 58.69 | -0.42% | 0.35x | WEAK 19/100 | EXTREME 88/100 | Do nothing |
| 8 | XDG/USD ⭐ | 0.0589718 | 56.37 | +0.19% | 1.12x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1669.74 | 54.63 | +0.33% | 0.54x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.293349 | 48.58 | -0.05% | 0.74x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SPX/USD | 0.2777 | 44.49 | +0.51% | 94.55x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 12 | ICNT/USD | 0.2899 | 35.92 | -0.82% | 0.23x | WEAK 13/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.0286 | 88.62 | +1.56% | 1.12x | 11422 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 2 | LINK/USD ⭐ | 8.93999 | 60.42 | +0.32% | 10.11x | 6223 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.67 | 58.68 | +0.42% | 11.47x | 5043 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0589718 | 49.77 | +0.19% | 1.12x | 6571 | MODERATE 60/100 | HIGH 62/100 | Watch |

**Same-run overlap:** FIGHT/USD, SUI/USD, LINK/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
