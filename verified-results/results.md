# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T02:00:14.042776+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50204360542
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7909ca1564035d34c98624ed4596398892d19a1d (atomic ledger/results publication)
**Ledger generation:** 4545 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1189 | 74.550 | 67.189 | +2.94% | -0.17% | 1.82x | 16.8 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5687 | 70.645 | 67.544 | +1.92% | -0.35% | 1.49x | 1.8 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.88 | 70.392 | 58.348 | +0.59% | +0.00% | 2.20x | 1.6 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ADA/USD | 0.129762 | 67.418 | 66.913 | +2.21% | -0.45% | 1.27x | 7.1 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2283 | 63.700 | 58.786 | +3.16% | +1.02% | 0.98x | 13.1 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2573 | 60.456 | 61.861 | +1.23% | -0.16% | 0.94x | 3.5 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 45158 | 59.301 | 60.983 | +0.86% | -0.28% | 0.97x | 0.0 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XLM/USD | 0.119606 | 57.410 | 60.142 | +0.91% | -0.35% | 0.90x | 2.5 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | LTC/USD | 41.16 | 56.842 | 54.959 | +0.34% | +0.17% | 1.10x | 4.9 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.77046 | 56.007 | 63.014 | +1.20% | -0.21% | 0.40x | 0.8 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1447.01 | 51.198 | 60.612 | +0.81% | -0.22% | 0.17x | 0.1 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.046183 | 49.439 | 59.349 | +1.22% | -0.37% | 0.19x | 3.3 | 2026-12-18T02:00:05.644630+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 67.544 | 0.5687 | -0.35% | 1.49x |
| 2 | ENA/USD | 67.189 | 0.1189 | -0.17% | 1.82x |
| 3 | ADA/USD | 66.913 | 0.129762 | -0.45% | 1.27x |
| 4 | XRP/USD | 63.014 | 0.77046 | -0.21% | 0.40x |
| 5 | NEAR/USD | 61.861 | 2.2573 | -0.16% | 0.94x |
| 6 | XBT/USD | 60.983 | 45158 | -0.28% | 0.97x |
| 7 | ETH/USD | 60.612 | 1447.01 | -0.22% | 0.17x |
| 8 | XLM/USD | 60.142 | 0.119606 | -0.35% | 0.90x |
| 9 | XDG/USD | 59.349 | 0.046183 | -0.37% | 0.19x |
| 10 | WLD/USD | 58.786 | 0.2283 | +1.02% | 0.98x |
| 11 | HYPE/USD | 58.348 | 62.88 | +0.00% | 2.20x |
| 12 | LTC/USD | 54.959 | 41.16 | +0.17% | 1.10x |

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

- Persisted scans: 4545; predictions: 44412; observations: 2746954.
- Matured sampled outcomes across 1/6/24/48h: 132275; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 993 (sampled only; not a success-rate estimate).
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

**Writer:** 50204360542 · **Generation:** 4545 · **Legacy run:** 50204360542
**Main quote time:** 2026-12-18T02:00:14.042776+00:00 · **Legacy report time:** 2026-12-18T02:00:43.207858+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1189 | 74.55 | -0.17% | 1.82x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 2 | SUI/USD | 0.5687 | 70.65 | -0.35% | 1.49x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 62.88 | 70.39 | +0.00% | 2.20x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | ADA/USD | 0.129762 | 67.42 | -0.45% | 1.27x | WEAK 44/100 | HIGH 61/100 | Watch |
| 5 | WLD/USD | 0.2283 | 63.70 | +1.02% | 0.98x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 6 | NEAR/USD | 2.2573 | 60.46 | -0.16% | 0.94x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD | 45158 | 59.30 | -0.28% | 0.97x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | XLM/USD | 0.119606 | 57.41 | -0.35% | 0.90x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | LTC/USD | 41.16 | 56.84 | +0.17% | 1.10x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.77046 | 56.01 | -0.21% | 0.40x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ETH/USD | 1447.01 | 51.20 | -0.22% | 0.17x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.046183 | 49.44 | -0.37% | 0.19x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
