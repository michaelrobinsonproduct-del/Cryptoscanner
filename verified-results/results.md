# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T04:45:54.473534+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50973927966
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2d495d1a6d777c41d2b74dccd3b30d795e340a82 (atomic ledger/results publication)
**Ledger generation:** 4971 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15561 | 113.275 | 87.764 | +5.37% | +2.10% | 5.99x | 9.6 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1494.05 | 72.712 | 58.867 | +0.56% | -0.23% | 3.45x | 0.1 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 45621.2 | 64.445 | 64.687 | +1.39% | -0.06% | 1.00x | 0.0 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5612 | 61.205 | 56.612 | +0.36% | +0.04% | 1.44x | 1.8 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 41.97 | 54.842 | 56.503 | +0.74% | +0.19% | 0.74x | 2.4 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZEC/USD | 612.57 | 53.796 | 56.213 | +0.55% | +0.20% | 0.66x | 5.2 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.931e-06 | 51.323 | 36.831 | +0.49% | -0.10% | 5.19x | 5.1 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02325 | 48.361 | 33.576 | +0.69% | -0.04% | 7.15x | 4.3 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | TAO/USD | 167.8311 | 45.554 | 50.608 | +0.63% | +0.04% | 0.48x | 5.8 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.11216 | 43.976 | 52.081 | +0.69% | -0.14% | 0.26x | 2.0 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0480285 | 41.325 | 43.764 | +0.70% | -0.16% | 0.83x | 3.5 | 2026-12-22T04:45:46.345294+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 87.764 | 0.15561 | +2.10% | 5.99x |
| 2 | XBT/USD | 64.687 | 45621.2 | -0.06% | 1.00x |
| 3 | ETH/USD | 58.867 | 1494.05 | -0.23% | 3.45x |
| 4 | SUI/USD | 56.612 | 0.5612 | +0.04% | 1.44x |
| 5 | LTC/USD | 56.503 | 41.97 | +0.19% | 0.74x |
| 6 | ZEC/USD | 56.213 | 612.57 | +0.20% | 0.66x |
| 7 | XLM/USD | 52.081 | 0.11216 | -0.14% | 0.26x |
| 8 | TAO/USD | 50.608 | 167.8311 | +0.04% | 0.48x |
| 9 | XDG/USD | 43.764 | 0.0480285 | -0.16% | 0.83x |
| 10 | PEPE/USD | 36.831 | 3.931e-06 | -0.10% | 5.19x |
| 11 | XPL/USD | 33.576 | 0.02325 | -0.04% | 7.15x |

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

- Persisted scans: 4971; predictions: 48365; observations: 3003600.
- Matured sampled outcomes across 1/6/24/48h: 141986; gap abstentions: 48609. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50973927966 · **Generation:** 4971 · **Legacy run:** 50973927966
**Main quote time:** 2026-12-22T04:45:54.473534+00:00 · **Legacy report time:** 2026-12-22T04:46:44.027396+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15561 | 113.27 | +2.10% | 5.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1494.05 | 72.71 | -0.23% | 3.45x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 45621.2 | 64.45 | -0.06% | 1.00x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | SUI/USD | 0.5612 | 61.20 | +0.04% | 1.44x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 5 | LTC/USD | 41.97 | 54.84 | +0.19% | 0.74x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZEC/USD | 612.57 | 53.80 | +0.20% | 0.66x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEPE/USD | 3.931e-06 | 51.32 | -0.10% | 5.19x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 8 | XPL/USD | 0.02325 | 48.36 | -0.04% | 7.15x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 9 | TAO/USD | 167.8311 | 45.55 | +0.04% | 0.48x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.11216 | 43.98 | -0.14% | 0.26x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0480285 | 41.32 | -0.16% | 0.83x | WEAK 26/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15561 | 99.31 | +2.10% | 5.99x | 27974 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
