# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T10:18:46.518169+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48279081889
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c060a2c53ba5b55ba55d58c38321a209daae9bee (atomic ledger/results publication)
**Ledger generation:** 3531 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48503.8 | 78.507 | 72.899 | +2.56% | +0.61% | 1.26x | 0.0 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SOL/USD | 60.39 | 77.413 | 62.500 | +1.19% | +0.22% | 2.38x | 1.7 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1440.95 | 77.355 | 61.125 | +0.88% | +0.25% | 4.95x | 0.1 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 353 | 75.664 | 67.311 | +1.78% | +0.71% | 1.48x | 0.3 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79898 | 66.426 | 64.232 | +1.33% | +0.18% | 1.13x | 0.1 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HYPE/USD | 60.8 | 64.759 | 70.819 | +2.49% | +0.12% | 0.34x | 3.3 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SYRUP/USD | 0.08087 | 64.495 | 68.709 | +7.86% | +0.45% | 0.36x | 16.1 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | ADA/USD | 0.128442 | 58.730 | 52.956 | +0.72% | +0.35% | 1.40x | 3.3 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 9 | APE/USD | 0.0424 | 56.529 | 61.141 | +5.29% | -1.10% | 1.09x | 16.5 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.30639 | 50.927 | 57.010 | +0.56% | +0.37% | 0.21x | 3.8 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XLM/USD | 0.122125 | 50.660 | 49.177 | +0.70% | +0.76% | 0.77x | 1.3 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.71 | 37.285 | 38.631 | +0.60% | +0.51% | 0.61x | 3.5 | 2026-12-09T10:18:38.829092+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 72.899 | 48503.8 | +0.61% | 1.26x |
| 2 | HYPE/USD | 70.819 | 60.8 | +0.12% | 0.34x |
| 3 | SYRUP/USD | 68.709 | 0.08087 | +0.45% | 0.36x |
| 4 | XMR/USD | 67.311 | 353 | +0.71% | 1.48x |
| 5 | XRP/USD | 64.232 | 0.79898 | +0.18% | 1.13x |
| 6 | SOL/USD | 62.500 | 60.39 | +0.22% | 2.38x |
| 7 | APE/USD | 61.141 | 0.0424 | -1.10% | 1.09x |
| 8 | ETH/USD | 61.125 | 1440.95 | +0.25% | 4.95x |
| 9 | LINK/USD | 57.010 | 7.30639 | +0.37% | 0.21x |
| 10 | ADA/USD | 52.956 | 0.128442 | +0.35% | 1.40x |
| 11 | XLM/USD | 49.177 | 0.122125 | +0.76% | 0.77x |
| 12 | AVAX/USD | 38.631 | 5.71 | +0.51% | 0.61x |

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

- Persisted scans: 3531; predictions: 33100; observations: 2140155.
- Matured sampled outcomes across 1/6/24/48h: 93295; gap abstentions: 35845. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48279081889 · **Generation:** 3531 · **Legacy run:** 48279081889
**Main quote time:** 2026-12-09T10:18:46.518169+00:00 · **Legacy report time:** 2026-12-09T10:19:11.344261+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48503.8 | 78.51 | +0.61% | 1.26x | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 60.39 | 77.41 | +0.22% | 2.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1440.95 | 77.36 | +0.25% | 4.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 353 | 75.66 | +0.71% | 1.48x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.79898 | 66.43 | +0.18% | 1.13x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD | 60.8 | 64.76 | +0.12% | 0.34x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 7 | SYRUP/USD | 0.08087 | 64.49 | +0.45% | 0.36x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 8 | ADA/USD | 0.128442 | 58.73 | +0.35% | 1.40x | STRONG 74/100 | HIGH 55/100 | Watch |
| 9 | APE/USD | 0.0424 | 56.53 | -1.10% | 1.09x | WEAK 33/100 | VERY_HIGH 83/100 | Do nothing |
| 10 | LINK/USD | 7.30639 | 50.93 | +0.37% | 0.21x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 11 | XLM/USD | 0.122125 | 50.66 | +0.76% | 0.77x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 12 | AVAX/USD | 5.71 | 37.29 | +0.51% | 0.61x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48505.2 | 85.55 | +0.61% | 1.26x | 135588 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 353 | 76.84 | +0.71% | 1.48x | 8980 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1441.08 | 71.27 | +0.25% | 4.95x | 45886 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 60.41 | 69.55 | +0.22% | 2.38x | 40383 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.79884 | 68.53 | +0.18% | 1.13x | 27753 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | LTC/USD | 35.26 | 61.30 | +0.31% | 1.76x | 13498 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, SOL/USD, ETH/USD, XMR/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
