# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T05:15:37.995578+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49070198839
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce7a6e4b28c8e05853b1e327341c94f110d63a45 (atomic ledger/results publication)
**Ledger generation:** 3973 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 731.88 | 94.210 | 72.471 | +2.51% | +1.35% | 5.24x | 0.1 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.0163 | 90.264 | 74.924 | +6.07% | +1.63% | 1.72x | 13.7 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 61.13 | 88.331 | 74.411 | +3.10% | +0.18% | 2.30x | 1.6 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 58.32 | 88.288 | 69.224 | +2.15% | +0.81% | 19.87x | 1.7 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1486.43 | 87.607 | 68.856 | +1.98% | +0.75% | 17.05x | 0.1 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 48406.1 | 84.623 | 66.163 | +1.69% | +0.69% | 28.15x | 1.3 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.79028 | 84.238 | 65.470 | +1.69% | +0.75% | 28.98x | 2.7 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | NEAR/USD | 2.5301 | 79.898 | 64.740 | +2.30% | +1.68% | 1.68x | 7.9 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | TNSR/USD | 0.0178 | 74.125 | 65.256 | +11.46% | -1.23% | 2.80x | 22.6 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 89/100 | Do nothing | WATCH |
| 10 | ETC/USD | 5.108 | 72.729 | 63.692 | +9.85% | +3.51% | 0.15x | 33.3 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 97/100 | Do nothing | WATCH |
| 11 | VVV/USD | 23.251 | 68.018 | 63.351 | +4.41% | +1.01% | 0.96x | 7.7 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5494 | 63.007 | 45.720 | +2.10% | +0.46% | 12.69x | 1.8 | 2026-12-13T05:15:32.090290+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 74.924 | 4.0163 | +1.63% | 1.72x |
| 2 | HYPE/USD | 74.411 | 61.13 | +0.18% | 2.30x |
| 3 | ZEC/USD | 72.471 | 731.88 | +1.35% | 5.24x |
| 4 | SOL/USD | 69.224 | 58.32 | +0.81% | 19.87x |
| 5 | ETH/USD | 68.856 | 1486.43 | +0.75% | 17.05x |
| 6 | XBT/USD | 66.163 | 48406.1 | +0.69% | 28.15x |
| 7 | XRP/USD | 65.470 | 0.79028 | +0.75% | 28.98x |
| 8 | TNSR/USD | 65.256 | 0.0178 | -1.23% | 2.80x |
| 9 | NEAR/USD | 64.740 | 2.5301 | +1.68% | 1.68x |
| 10 | ETC/USD | 63.692 | 5.108 | +3.51% | 0.15x |
| 11 | VVV/USD | 63.351 | 23.251 | +1.01% | 0.96x |
| 12 | DOT/USD | 45.720 | 0.5494 | +0.46% | 12.69x |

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

- Persisted scans: 3973; predictions: 37904; observations: 2404102.
- Matured sampled outcomes across 1/6/24/48h: 110755; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 899 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49070198839 · **Generation:** 3973 · **Legacy run:** 49070198839
**Main quote time:** 2026-12-13T05:15:37.995578+00:00 · **Legacy report time:** 2026-12-13T05:16:17.220168+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 731.88 | 94.21 | +1.35% | 5.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.0163 | 90.26 | +1.63% | 1.72x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 61.13 | 88.33 | +0.18% | 2.30x | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 58.32 | 88.29 | +0.81% | 19.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1486.43 | 87.61 | +0.75% | 17.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 48406.1 | 84.62 | +0.69% | 28.15x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.79028 | 84.24 | +0.75% | 28.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | NEAR/USD ⭐ | 2.5301 | 79.90 | +1.68% | 1.68x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | TNSR/USD | 0.0178 | 74.12 | -1.23% | 2.80x | MODERATE 57/100 | EXTREME 89/100 | Do nothing |
| 10 | ETC/USD | 5.108 | 72.73 | +3.51% | 0.15x | MODERATE 56/100 | EXTREME 97/100 | Do nothing |
| 11 | VVV/USD | 23.251 | 68.02 | +1.01% | 0.96x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 12 | DOT/USD | 0.5494 | 63.01 | +0.46% | 12.69x | STRONG 87/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 58.39 | 86.34 | +0.81% | 19.87x | 24676 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1486.86 | 86.28 | +0.75% | 17.05x | 26669 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 732.09 | 86.27 | +1.35% | 5.24x | 12420 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 61.12 | 84.06 | +0.18% | 2.30x | 6911 | STRONG 97/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD ⭐ | 4.0572 | 83.84 | +1.63% | 1.72x | 6808 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 48433.8 | 82.99 | +0.69% | 28.15x | 108920 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | FIGHT/USD | 0.03438 | 82.37 | +2.07% | 2.41x | 2460 | STRONG 81/100 | VERY_HIGH 82/100 | Watch |
| 8 | XRP/USD ⭐ | 0.79066 | 79.28 | +0.75% | 28.98x | 15128 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | NEAR/USD ⭐ | 2.5321 | 77.42 | +1.68% | 1.68x | 8158 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, UNI/USD, HYPE/USD, SOL/USD, ETH/USD, XBT/USD, XRP/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
