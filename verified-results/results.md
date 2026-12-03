# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T14:58:37.040171+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47132152219
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 6020d02e6d16d249457975c9244206dcc87c0ca2 (atomic ledger/results publication)
**Ledger generation:** 2874 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.5256 | 99.728 | 74.730 | +4.24% | +2.00% | 2.63x | 0.7 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.4404 | 93.666 | 93.156 | +9.51% | -0.99% | 1.54x | 13.7 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 3 | INJ/USD | 6.32 | 83.794 | 78.757 | +4.91% | -1.99% | 3.98x | 7.9 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | STRONG 72/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.0495 | 81.396 | 74.498 | +3.82% | +1.66% | 0.86x | 2.0 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PAXG/USD | 3743.15 | 78.527 | 75.584 | +3.14% | -0.15% | 1.37x | 2.7 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8467 | 64.707 | 79.436 | +9.17% | -2.23% | 0.64x | 11.8 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | MORPHO/USD | 1.60349 | 64.345 | 54.373 | +3.86% | -0.28% | 2.14x | 14.7 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.4e-06 | 63.866 | 60.590 | +1.43% | -0.50% | 1.58x | 8.9 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.05098 | 61.241 | 55.219 | +2.00% | -0.63% | 1.92x | 3.9 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CT/USD | 0.1443 | 58.730 | 66.246 | +7.29% | -0.55% | 0.52x | 20.8 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | WEAK 24/100 | EXTREME 100/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3742.3 | 57.494 | 60.747 | +3.03% | -0.21% | 0.78x | 0.5 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | OP/USD | 0.0736 | 52.971 | 47.883 | +2.69% | -1.98% | 2.59x | 8.2 | 2026-12-03T14:58:28.681772+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 93.156 | 3.4404 | -0.99% | 1.54x |
| 2 | TRUMP/USD | 79.436 | 0.8467 | -2.23% | 0.64x |
| 3 | INJ/USD | 78.757 | 6.32 | -1.99% | 3.98x |
| 4 | PAXG/USD | 75.584 | 3743.15 | -0.15% | 1.37x |
| 5 | PEARL/USD | 74.730 | 1.5256 | +2.00% | 2.63x |
| 6 | NIGHT/USD | 74.498 | 0.0495 | +1.66% | 0.86x |
| 7 | CT/USD | 66.246 | 0.1443 | -0.55% | 0.52x |
| 8 | XAUT/USD | 60.747 | 3742.3 | -0.21% | 0.78x |
| 9 | PEPE/USD | 60.590 | 3.4e-06 | -0.50% | 1.58x |
| 10 | HBAR/USD | 55.219 | 0.05098 | -0.63% | 1.92x |
| 11 | MORPHO/USD | 54.373 | 1.60349 | -0.28% | 2.14x |
| 12 | OP/USD | 47.883 | 0.0736 | -1.98% | 2.59x |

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

- Persisted scans: 2874; predictions: 26191; observations: 1743227.
- Matured sampled outcomes across 1/6/24/48h: 72815; gap abstentions: 27483. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47132152219 · **Generation:** 2874 · **Legacy run:** 47132152219
**Main quote time:** 2026-12-03T14:58:37.040171+00:00 · **Legacy report time:** 2026-12-03T14:59:24.511137+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5256 | 99.73 | +2.00% | 2.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 3.4404 | 93.67 | -0.99% | 1.54x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 3 | INJ/USD | 6.32 | 83.79 | -1.99% | 3.98x | STRONG 72/100 | HIGH 65/100 | Do nothing |
| 4 | NIGHT/USD | 0.0495 | 81.40 | +1.66% | 0.86x | STRONG 71/100 | HIGH 62/100 | Watch |
| 5 | PAXG/USD | 3743.15 | 78.53 | -0.15% | 1.37x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | TRUMP/USD | 0.8467 | 64.71 | -2.23% | 0.64x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 7 | MORPHO/USD | 1.60349 | 64.35 | -0.28% | 2.14x | MODERATE 57/100 | VERY_HIGH 72/100 | Watch |
| 8 | PEPE/USD | 3.4e-06 | 63.87 | -0.50% | 1.58x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | HBAR/USD | 0.05098 | 61.24 | -0.63% | 1.92x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 10 | CT/USD | 0.1443 | 58.73 | -0.55% | 0.52x | WEAK 24/100 | EXTREME 100/100 | Do nothing |
| 11 | XAUT/USD | 3742.3 | 57.49 | -0.21% | 0.78x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | OP/USD | 0.0736 | 52.97 | -1.98% | 2.59x | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.532 | 95.02 | +2.00% | 2.63x | 15654 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SPK/USD | 0.01387 | 64.86 | +0.33% | 1.31x | 2324 | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
