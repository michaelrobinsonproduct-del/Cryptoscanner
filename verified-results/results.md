# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T13:17:14.540947+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50060409864
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e2c34366aa3a5e288a01583179536c748460d7f2 (atomic ledger/results publication)
**Ledger generation:** 4494 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.48165 | 112.235 | 96.610 | +7.56% | +0.13% | 6.18x | 6.8 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XRP/USD | 0.76842 | 106.601 | 89.031 | +4.87% | +0.51% | 4.84x | 0.1 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1442.15 | 101.590 | 97.898 | +6.13% | +0.07% | 1.34x | 0.1 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5603 | 99.386 | 98.480 | +6.34% | -0.23% | 1.21x | 1.8 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XLM/USD | 0.119572 | 92.308 | 89.491 | +5.42% | +0.01% | 1.27x | 6.9 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ADA/USD | 0.129496 | 92.060 | 97.297 | +7.51% | -0.29% | 0.62x | 5.4 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03452 | 90.943 | 93.268 | +6.18% | +0.50% | 0.52x | 5.8 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 57.1 | 90.893 | 91.383 | +5.45% | +0.32% | 0.79x | 3.5 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1126 | 87.341 | 91.957 | +10.07% | -0.09% | 0.58x | 8.9 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TAO/USD | 160.2729 | 86.582 | 93.104 | +5.99% | -0.27% | 0.48x | 7.6 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0462151 | 86.386 | 78.588 | +4.98% | +0.16% | 1.70x | 1.3 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 12 | AAVE/USD | 91.78 | 82.800 | 91.405 | +6.35% | +0.11% | 0.08x | 6.5 | 2026-12-17T13:17:06.034272+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 98.480 | 0.5603 | -0.23% | 1.21x |
| 2 | ETH/USD | 97.898 | 1442.15 | +0.07% | 1.34x |
| 3 | ADA/USD | 97.297 | 0.129496 | -0.29% | 0.62x |
| 4 | LINK/USD | 96.610 | 7.48165 | +0.13% | 6.18x |
| 5 | NIGHT/USD | 93.268 | 0.03452 | +0.50% | 0.52x |
| 6 | TAO/USD | 93.104 | 160.2729 | -0.27% | 0.48x |
| 7 | ENA/USD | 91.957 | 0.1126 | -0.09% | 0.58x |
| 8 | AAVE/USD | 91.405 | 91.78 | +0.11% | 0.08x |
| 9 | SOL/USD | 91.383 | 57.1 | +0.32% | 0.79x |
| 10 | XLM/USD | 89.491 | 0.119572 | +0.01% | 1.27x |
| 11 | XRP/USD | 89.031 | 0.76842 | +0.51% | 4.84x |
| 12 | XDG/USD | 78.588 | 0.0462151 | +0.16% | 1.70x |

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

- Persisted scans: 4494; predictions: 43800; observations: 2716469.
- Matured sampled outcomes across 1/6/24/48h: 129447; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50060409864 · **Generation:** 4494 · **Legacy run:** 50060409864
**Main quote time:** 2026-12-17T13:17:14.540947+00:00 · **Legacy report time:** 2026-12-17T13:17:54.332874+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.48165 | 112.24 | +0.13% | 6.18x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.76842 | 106.60 | +0.51% | 4.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1442.15 | 101.59 | +0.07% | 1.34x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.5603 | 99.39 | -0.23% | 1.21x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 5 | XLM/USD | 0.119572 | 92.31 | +0.01% | 1.27x | STRONG 71/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD | 0.129496 | 92.06 | -0.29% | 0.62x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | NIGHT/USD | 0.03452 | 90.94 | +0.50% | 0.52x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 57.1 | 90.89 | +0.32% | 0.79x | STRONG 75/100 | HIGH 62/100 | Watch |
| 9 | ENA/USD | 0.1126 | 87.34 | -0.09% | 0.58x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 10 | TAO/USD | 160.2729 | 86.58 | -0.27% | 0.48x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD ⭐ | 0.0462151 | 86.39 | +0.16% | 1.70x | STRONG 88/100 | HIGH 55/100 | Watch |
| 12 | AAVE/USD | 91.78 | 82.80 | +0.11% | 0.08x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1442.43 | 100.00 | +0.07% | 1.34x | 54855 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.76815 | 100.00 | +0.51% | 4.84x | 27019 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 7.47826 | 96.40 | +0.13% | 6.18x | 9006 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.046235 | 96.08 | +0.16% | 1.70x | 9556 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, XRP/USD, ETH/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
