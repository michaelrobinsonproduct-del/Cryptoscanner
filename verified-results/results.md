# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T08:50:01.601167+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46384297352
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** dfb6112d7b406a3fb00d48dd4c85323f08810396 (atomic ledger/results publication)
**Ledger generation:** 2422 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.07746 | 78.914 | 73.196 | +7.20% | +0.86% | 1.14x | 12.9 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | HYPE/USD | 66.47 | 73.064 | 60.517 | +0.90% | -0.17% | 2.34x | 1.5 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 754.14 | 70.118 | 56.479 | +0.50% | -0.27% | 5.48x | 4.0 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.9961 | 64.851 | 62.615 | +1.42% | +0.29% | 1.08x | 4.7 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DOT/USD | 0.6409 | 58.220 | 42.361 | +1.62% | +0.17% | 4.10x | 3.1 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0575997 | 57.723 | 54.259 | +0.28% | -0.22% | 1.46x | 0.1 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 7 | AAVE/USD | 92.65 | 57.438 | 42.438 | +1.14% | +0.00% | 3.61x | 4.3 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 8 | XRP/USD | 0.94142 | 56.816 | 57.686 | +0.39% | -0.05% | 0.94x | 0.1 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | SOL/USD | 71.58 | 55.585 | 56.853 | +0.36% | +0.01% | 0.87x | 1.4 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1659.18 | 54.551 | 56.933 | +0.28% | -0.15% | 0.84x | 0.1 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.515e-06 | 44.755 | 50.764 | +1.27% | +0.00% | 0.40x | 2.8 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.122365 | 42.899 | 47.796 | +0.29% | -0.17% | 0.59x | 1.1 | 2026-11-30T08:49:53.087046+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 73.196 | 0.07746 | +0.86% | 1.14x |
| 2 | NEAR/USD | 62.615 | 2.9961 | +0.29% | 1.08x |
| 3 | HYPE/USD | 60.517 | 66.47 | -0.17% | 2.34x |
| 4 | XRP/USD | 57.686 | 0.94142 | -0.05% | 0.94x |
| 5 | ETH/USD | 56.933 | 1659.18 | -0.15% | 0.84x |
| 6 | SOL/USD | 56.853 | 71.58 | +0.01% | 0.87x |
| 7 | ZEC/USD | 56.479 | 754.14 | -0.27% | 5.48x |
| 8 | XDG/USD | 54.259 | 0.0575997 | -0.22% | 1.46x |
| 9 | PEPE/USD | 50.764 | 3.515e-06 | +0.00% | 0.40x |
| 10 | XLM/USD | 47.796 | 0.122365 | -0.17% | 0.59x |
| 11 | AAVE/USD | 42.438 | 92.65 | +0.00% | 3.61x |
| 12 | DOT/USD | 42.361 | 0.6409 | +0.17% | 4.10x |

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

- Persisted scans: 2422; predictions: 21411; observations: 1467410.
- Matured sampled outcomes across 1/6/24/48h: 55223; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46384297352 · **Generation:** 2422 · **Legacy run:** 46384297352
**Main quote time:** 2026-11-30T08:50:01.601167+00:00 · **Legacy report time:** 2026-11-30T08:50:57.060993+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.07746 | 78.91 | +0.86% | 1.14x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |
| 2 | HYPE/USD ⭐ | 66.47 | 73.06 | -0.17% | 2.34x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 754.14 | 70.12 | -0.27% | 5.48x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.9961 | 64.85 | +0.29% | 1.08x | STRONG 77/100 | HIGH 62/100 | Watch |
| 5 | DOT/USD | 0.6409 | 58.22 | +0.17% | 4.10x | STRONG 74/100 | HIGH 60/100 | Watch |
| 6 | XDG/USD | 0.0575997 | 57.72 | -0.22% | 1.46x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 7 | AAVE/USD | 92.65 | 57.44 | +0.00% | 3.61x | STRONG 74/100 | HIGH 60/100 | Watch |
| 8 | XRP/USD | 0.94142 | 56.82 | -0.05% | 0.94x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | SOL/USD | 71.58 | 55.58 | +0.01% | 0.87x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD | 1659.18 | 54.55 | -0.15% | 0.84x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | PEPE/USD | 3.515e-06 | 44.76 | +0.00% | 0.40x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.122365 | 42.90 | -0.17% | 0.59x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 4.0655 | 84.14 | +2.81% | 2.76x | 1995 | STRONG 82/100 | VERY_HIGH 77/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.9922 | 60.48 | +0.43% | 1.27x | 13196 | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 66.43 | 58.74 | +0.06% | 1.64x | 23043 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
