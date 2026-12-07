# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T15:23:49.639616+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47852659584
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f68c3608a8999a6a5f8e2a6a07ebfa742dce8475 (atomic ledger/results publication)
**Ledger generation:** 3405 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.675e-06 | 90.186 | 83.835 | +4.73% | -0.68% | 1.97x | 8.2 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XPL/USD | 0.02528 | 86.189 | 74.291 | +7.94% | +0.71% | 1.84x | 11.9 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.78715 | 84.199 | 70.636 | +2.33% | -0.29% | 2.85x | 1.4 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 313.82 | 79.436 | 86.007 | +5.23% | -0.93% | 0.81x | 11.2 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | A/USD | 0.05682 | 76.764 | 65.610 | +9.29% | -0.77% | 4.78x | 21.1 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | STX/USD | 0.2158 | 72.207 | 58.841 | +5.11% | -0.28% | 2.48x | 18.6 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | BCH/USD | 186.58 | 71.903 | 60.890 | +3.43% | -0.80% | 2.69x | 9.7 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 47127.1 | 63.836 | 66.134 | +1.60% | -0.03% | 0.79x | 0.1 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1454.29 | 63.133 | 65.614 | +1.65% | -0.51% | 1.01x | 1.9 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0491558 | 58.520 | 55.989 | +0.32% | -0.31% | 1.41x | 2.5 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.04557 | 57.668 | 43.981 | +0.42% | -0.26% | 2.66x | 4.4 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XLM/USD | 0.122127 | 57.614 | 60.948 | +2.06% | -1.20% | 1.26x | 5.9 | 2026-12-07T15:23:40.928845+00:00 | Not calibrated | WEAK 39/100 | HIGH 65/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 86.007 | 313.82 | -0.93% | 0.81x |
| 2 | PEPE/USD | 83.835 | 3.675e-06 | -0.68% | 1.97x |
| 3 | XPL/USD | 74.291 | 0.02528 | +0.71% | 1.84x |
| 4 | XRP/USD | 70.636 | 0.78715 | -0.29% | 2.85x |
| 5 | XBT/USD | 66.134 | 47127.1 | -0.03% | 0.79x |
| 6 | ETH/USD | 65.614 | 1454.29 | -0.51% | 1.01x |
| 7 | A/USD | 65.610 | 0.05682 | -0.77% | 4.78x |
| 8 | XLM/USD | 60.948 | 0.122127 | -1.20% | 1.26x |
| 9 | BCH/USD | 60.890 | 186.58 | -0.80% | 2.69x |
| 10 | STX/USD | 58.841 | 0.2158 | -0.28% | 2.48x |
| 11 | XDG/USD | 55.989 | 0.0491558 | -0.31% | 1.41x |
| 12 | NIGHT/USD | 43.981 | 0.04557 | -0.26% | 2.66x |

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

- Persisted scans: 3405; predictions: 31784; observations: 2065274.
- Matured sampled outcomes across 1/6/24/48h: 90517; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 619 (sampled only; not a success-rate estimate).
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

**Writer:** 47852659584 · **Generation:** 3405 · **Legacy run:** 47852659584
**Main quote time:** 2026-12-07T15:23:49.639616+00:00 · **Legacy report time:** 2026-12-07T15:24:19.861800+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.675e-06 | 90.19 | -0.68% | 1.97x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | XPL/USD ⭐ | 0.02528 | 86.19 | +0.71% | 1.84x | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 3 | XRP/USD | 0.78715 | 84.20 | -0.29% | 2.85x | STRONG 72/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 313.82 | 79.44 | -0.93% | 0.81x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 5 | A/USD | 0.05682 | 76.76 | -0.77% | 4.78x | MODERATE 58/100 | EXTREME 85/100 | Do nothing |
| 6 | STX/USD | 0.2158 | 72.21 | -0.28% | 2.48x | MODERATE 61/100 | VERY_HIGH 72/100 | Watch |
| 7 | BCH/USD | 186.58 | 71.90 | -0.80% | 2.69x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 47127.1 | 63.84 | -0.03% | 0.79x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1454.29 | 63.13 | -0.51% | 1.01x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0491558 | 58.52 | -0.31% | 1.41x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 11 | NIGHT/USD | 0.04557 | 57.67 | -0.26% | 2.66x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 12 | XLM/USD | 0.122127 | 57.61 | -1.20% | 1.26x | WEAK 39/100 | HIGH 65/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.0254 | 78.62 | +0.71% | 1.84x | 6430 | STRONG 89/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
