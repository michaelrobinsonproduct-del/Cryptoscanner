# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T17:45:54.701024+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49141814351
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 70af85d4a8ee924e58b58bfb2344c3cf9c521c6a (atomic ledger/results publication)
**Ledger generation:** 4027 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.9652 | 89.413 | 72.680 | +4.72% | +0.35% | 2.86x | 2.0 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 61.27 | 83.450 | 75.927 | +3.34% | +0.13% | 1.69x | 4.9 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78497 | 76.908 | 61.571 | +1.00% | +0.07% | 10.05x | 0.9 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 723.47 | 66.351 | 62.150 | +1.33% | +0.19% | 1.32x | 4.3 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VVV/USD | 23.128 | 66.017 | 64.992 | +3.86% | +0.16% | 1.02x | 3.9 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 47875.6 | 65.540 | 59.003 | +0.57% | +0.18% | 1.56x | 0.0 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1475.67 | 61.268 | 63.688 | +1.25% | +0.14% | 0.69x | 0.1 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 57.62 | 59.663 | 60.630 | +0.93% | +0.05% | 0.88x | 1.7 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.5044 | 52.969 | 61.433 | +1.26% | -0.13% | 0.22x | 4.8 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.123884 | 52.304 | 37.276 | +0.36% | +0.01% | 2.92x | 4.9 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0479279 | 47.959 | 42.904 | +0.78% | -0.16% | 1.59x | 2.8 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XLM/USD | 0.123293 | 46.086 | 42.615 | +0.31% | +0.18% | 1.25x | 4.3 | 2026-12-13T17:45:46.531639+00:00 | Not calibrated | MODERATE 48/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 75.927 | 61.27 | +0.13% | 1.69x |
| 2 | UNI/USD | 72.680 | 3.9652 | +0.35% | 2.86x |
| 3 | VVV/USD | 64.992 | 23.128 | +0.16% | 1.02x |
| 4 | ETH/USD | 63.688 | 1475.67 | +0.14% | 0.69x |
| 5 | ZEC/USD | 62.150 | 723.47 | +0.19% | 1.32x |
| 6 | XRP/USD | 61.571 | 0.78497 | +0.07% | 10.05x |
| 7 | NEAR/USD | 61.433 | 2.5044 | -0.13% | 0.22x |
| 8 | SOL/USD | 60.630 | 57.62 | +0.05% | 0.88x |
| 9 | XBT/USD | 59.003 | 47875.6 | +0.18% | 1.56x |
| 10 | XDG/USD | 42.904 | 0.0479279 | -0.16% | 1.59x |
| 11 | XLM/USD | 42.615 | 0.123293 | +0.18% | 1.25x |
| 12 | ADA/USD | 37.276 | 0.123884 | +0.01% | 2.92x |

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

- Persisted scans: 4027; predictions: 38552; observations: 2436610.
- Matured sampled outcomes across 1/6/24/48h: 113359; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 962 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49141814351 · **Generation:** 4027 · **Legacy run:** 49141814351
**Main quote time:** 2026-12-13T17:45:54.701024+00:00 · **Legacy report time:** 2026-12-13T17:46:39.739462+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9652 | 89.41 | +0.35% | 2.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 61.27 | 83.45 | +0.13% | 1.69x | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.78497 | 76.91 | +0.07% | 10.05x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD ⭐ | 723.47 | 66.35 | +0.19% | 1.32x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | VVV/USD ⭐ | 23.128 | 66.02 | +0.16% | 1.02x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD ⭐ | 47875.6 | 65.54 | +0.18% | 1.56x | STRONG 78/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1475.67 | 61.27 | +0.14% | 0.69x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 57.62 | 59.66 | +0.05% | 0.88x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 9 | NEAR/USD | 2.5044 | 52.97 | -0.13% | 0.22x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ADA/USD | 0.123884 | 52.30 | +0.01% | 2.92x | STRONG 71/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD | 0.0479279 | 47.96 | -0.16% | 1.59x | WEAK 44/100 | HIGH 61/100 | Watch |
| 12 | XLM/USD | 0.123293 | 46.09 | +0.18% | 1.25x | MODERATE 48/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.29 | 89.09 | +0.13% | 1.69x | 7650 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | UNI/USD ⭐ | 3.9658 | 87.25 | +0.35% | 2.86x | 7347 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 23.12 | 74.43 | +0.16% | 1.02x | 5195 | STRONG 72/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD ⭐ | 0.78531 | 70.46 | +0.07% | 10.05x | 14675 | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD ⭐ | 723.38 | 64.40 | +0.19% | 1.32x | 10299 | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 47884.8 | 61.87 | +0.18% | 1.56x | 107454 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, HYPE/USD, XRP/USD, ZEC/USD, VVV/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
