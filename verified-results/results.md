# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T06:13:17.602292+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46822449863
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 658f4616e56ec0c99ac601060f14cc5fbc51b7a6 (atomic ledger/results publication)
**Ledger generation:** 2692 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02733 | 69.067 | 77.338 | +9.28% | -0.30% | 0.32x | 33.1 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | WEAK 30/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | QNT/USD | 145.44 | 63.386 | 43.506 | +1.42% | +0.98% | 9.35x | 5.5 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0594708 | 63.152 | 61.103 | +1.35% | +0.31% | 1.05x | 0.0 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 4 | TRX/USD | 0.290275 | 61.757 | 47.559 | +0.69% | +0.24% | 2.30x | 0.0 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEAQ/USD | 0.02432 | 59.969 | 54.833 | +4.02% | +1.09% | 0.97x | 8.2 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | XMR/USD | 397.08 | 59.273 | 60.847 | +2.30% | -0.92% | 1.30x | 20.4 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | ETH/USD | 1666.61 | 51.080 | 57.059 | +0.30% | +0.17% | 0.32x | 0.1 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.669 | 46.901 | 53.630 | +0.25% | +0.33% | 0.16x | 3.0 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LTC/USD | 43.07 | 44.009 | 52.680 | +0.58% | +0.00% | 0.13x | 2.3 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | OP/USD | 0.0727 | 38.389 | 37.838 | +0.94% | +0.14% | 0.99x | 4.1 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ME/USD | 0.03343 | 29.156 | 28.709 | +0.30% | +0.12% | 0.98x | 9.0 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | SPX/USD | 0.2772 | 28.413 | 25.851 | +0.25% | +0.40% | 1.06x | 14.5 | 2026-12-02T06:13:09.551461+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 77.338 | 0.02733 | -0.30% | 0.32x |
| 2 | XDG/USD | 61.103 | 0.0594708 | +0.31% | 1.05x |
| 3 | XMR/USD | 60.847 | 397.08 | -0.92% | 1.30x |
| 4 | ETH/USD | 57.059 | 1666.61 | +0.17% | 0.32x |
| 5 | PEAQ/USD | 54.833 | 0.02432 | +1.09% | 0.97x |
| 6 | SUI/USD | 53.630 | 0.669 | +0.33% | 0.16x |
| 7 | LTC/USD | 52.680 | 43.07 | +0.00% | 0.13x |
| 8 | TRX/USD | 47.559 | 0.290275 | +0.24% | 2.30x |
| 9 | QNT/USD | 43.506 | 145.44 | +0.98% | 9.35x |
| 10 | OP/USD | 37.838 | 0.0727 | +0.14% | 0.99x |
| 11 | ME/USD | 28.709 | 0.03343 | +0.12% | 0.98x |
| 12 | SPX/USD | 25.851 | 0.2772 | +0.40% | 1.06x |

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

- Persisted scans: 2692; predictions: 24406; observations: 1632148.
- Matured sampled outcomes across 1/6/24/48h: 66221; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 283 (sampled only; not a success-rate estimate).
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

**Writer:** 46822449863 · **Generation:** 2692 · **Legacy run:** 46822449863
**Main quote time:** 2026-12-02T06:13:17.602292+00:00 · **Legacy report time:** 2026-12-02T06:14:11.709576+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02733 | 69.07 | -0.30% | 0.32x | WEAK 30/100 | EXTREME 88/100 | Do nothing |
| 2 | QNT/USD ⭐ | 145.44 | 63.39 | +0.98% | 9.35x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0594708 | 63.15 | +0.31% | 1.05x | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | TRX/USD ⭐ | 0.290275 | 61.76 | +0.24% | 2.30x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | PEAQ/USD | 0.02432 | 59.97 | +1.09% | 0.97x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 6 | XMR/USD | 397.08 | 59.27 | -0.92% | 1.30x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 7 | ETH/USD | 1666.61 | 51.08 | +0.17% | 0.32x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.669 | 46.90 | +0.33% | 0.16x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | LTC/USD | 43.07 | 44.01 | +0.00% | 0.13x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 10 | OP/USD | 0.0727 | 38.39 | +0.14% | 0.99x | WEAK 39/100 | HIGH 67/100 | Watch |
| 11 | ME/USD | 0.03343 | 29.16 | +0.12% | 0.98x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 12 | SPX/USD | 0.2772 | 28.41 | +0.40% | 1.06x | WEAK 44/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0594283 | 66.40 | +0.31% | 1.05x | 6373 | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | QNT/USD ⭐ | 145.44 | 60.53 | +0.98% | 9.35x | 4591 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 3 | TRX/USD ⭐ | 0.290237 | 58.65 | +0.24% | 2.30x | 5114 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** QNT/USD, XDG/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
