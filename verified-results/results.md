# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T01:39:23.690524+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47244621297
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 853f26862fa3a41b467c2a989648398b3b9fdf1d (atomic ledger/results publication)
**Ledger generation:** 2934 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09757 | 77.931 | 74.639 | +3.83% | -1.68% | 2.17x | 14.4 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | CLOUD/USD | 0.0639 | 74.687 | 68.035 | +10.75% | +0.00% | 1.67x | 15.7 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6577 | 62.814 | 62.532 | +1.18% | -0.71% | 1.39x | 1.5 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 8.64466 | 61.059 | 57.634 | +0.69% | -0.64% | 1.66x | 4.3 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.85963 | 56.634 | 61.959 | +1.18% | -0.60% | 0.77x | 2.6 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 954.3 | 56.149 | 60.857 | +1.17% | -0.83% | 0.95x | 4.6 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0567851 | 54.981 | 60.072 | +0.79% | -0.76% | 0.87x | 1.0 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | HBAR/USD | 0.05042 | 54.939 | 55.298 | +0.86% | -0.95% | 1.44x | 4.0 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 40.27 | 53.339 | 55.833 | +0.47% | -0.52% | 1.01x | 5.0 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XAUT/USD | 3717.5 | 51.774 | 52.101 | +0.28% | +0.06% | 0.94x | 0.3 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SOL/USD | 68.9 | 49.196 | 56.517 | +0.32% | -0.90% | 0.72x | 1.5 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PAXG/USD | 3718.62 | 49.168 | 56.280 | +0.27% | -0.03% | 0.30x | 1.2 | 2026-12-04T01:39:16.894950+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 74.639 | 0.09757 | -1.68% | 2.17x |
| 2 | CLOUD/USD | 68.035 | 0.0639 | +0.00% | 1.67x |
| 3 | SUI/USD | 62.532 | 0.6577 | -0.71% | 1.39x |
| 4 | XRP/USD | 61.959 | 0.85963 | -0.60% | 0.77x |
| 5 | ZEC/USD | 60.857 | 954.3 | -0.83% | 0.95x |
| 6 | XDG/USD | 60.072 | 0.0567851 | -0.76% | 0.87x |
| 7 | LINK/USD | 57.634 | 8.64466 | -0.64% | 1.66x |
| 8 | SOL/USD | 56.517 | 68.9 | -0.90% | 0.72x |
| 9 | PAXG/USD | 56.280 | 3718.62 | -0.03% | 0.30x |
| 10 | LTC/USD | 55.833 | 40.27 | -0.52% | 1.01x |
| 11 | HBAR/USD | 55.298 | 0.05042 | -0.95% | 1.44x |
| 12 | XAUT/USD | 52.101 | 3717.5 | +0.06% | 0.94x |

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

- Persisted scans: 2934; predictions: 26885; observations: 1779767.
- Matured sampled outcomes across 1/6/24/48h: 73995; gap abstentions: 28909. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47244621297 · **Generation:** 2934 · **Legacy run:** 47244621297
**Main quote time:** 2026-12-04T01:39:23.690524+00:00 · **Legacy report time:** 2026-12-04T01:40:23.263518+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09757 | 77.93 | -1.68% | 2.17x | MODERATE 64/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | CLOUD/USD | 0.0639 | 74.69 | +0.00% | 1.67x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 3 | SUI/USD | 0.6577 | 62.81 | -0.71% | 1.39x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 8.64466 | 61.06 | -0.64% | 1.66x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.85963 | 56.63 | -0.60% | 0.77x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | ZEC/USD | 954.3 | 56.15 | -0.83% | 0.95x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | XDG/USD | 0.0567851 | 54.98 | -0.76% | 0.87x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 8 | HBAR/USD | 0.05042 | 54.94 | -0.95% | 1.44x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 40.27 | 53.34 | -0.52% | 1.01x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | XAUT/USD | 3717.5 | 51.77 | +0.06% | 0.94x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 11 | SOL/USD | 68.9 | 49.20 | -0.90% | 0.72x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PAXG/USD | 3718.62 | 49.17 | -0.03% | 0.30x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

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
