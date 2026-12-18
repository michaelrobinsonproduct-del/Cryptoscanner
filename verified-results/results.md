# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T11:11:07.203208+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50282023967
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 62cb23c472a4b488ff6d2e1b4b7a48d26c29503d (atomic ledger/results publication)
**Ledger generation:** 4583 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0459093 | 72.797 | 57.073 | +0.62% | +0.14% | 3.04x | 0.2 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LINK/USD | 7.59815 | 72.266 | 66.873 | +2.00% | +0.12% | 1.48x | 1.7 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 3 | BLESS/USD | 0.009905 | 68.700 | 65.893 | +9.07% | +0.27% | 1.14x | 30.4 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | ETH/USD | 1441.06 | 68.606 | 57.711 | +0.39% | +0.29% | 1.94x | 0.1 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ICNT/USD | 0.4817 | 67.265 | 60.065 | +6.55% | +2.34% | 0.55x | 35.3 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | DRV/USD | 0.3476 | 66.755 | 72.860 | +9.41% | -0.59% | 0.69x | 12.1 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | PEPE/USD | 3.776e-06 | 65.451 | 49.655 | +0.69% | +0.16% | 6.44x | 5.3 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | CC/USD | 0.07605 | 65.316 | 66.557 | +3.91% | +0.36% | 0.70x | 1.3 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 63.58 | 59.927 | 65.410 | +1.71% | +0.36% | 0.27x | 3.1 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.2462 | 59.130 | 58.813 | +0.74% | +0.29% | 0.89x | 2.7 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.10378 | 55.698 | 64.388 | +1.69% | +0.02% | 0.12x | 4.8 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | MON/USD | 0.0082 | 50.900 | 59.319 | +2.89% | -0.49% | 0.40x | 24.4 | 2026-12-18T11:11:00.362774+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRV/USD | 72.860 | 0.3476 | -0.59% | 0.69x |
| 2 | LINK/USD | 66.873 | 7.59815 | +0.12% | 1.48x |
| 3 | CC/USD | 66.557 | 0.07605 | +0.36% | 0.70x |
| 4 | BLESS/USD | 65.893 | 0.009905 | +0.27% | 1.14x |
| 5 | HYPE/USD | 65.410 | 63.58 | +0.36% | 0.27x |
| 6 | ALGO/USD | 64.388 | 0.10378 | +0.02% | 0.12x |
| 7 | ICNT/USD | 60.065 | 0.4817 | +2.34% | 0.55x |
| 8 | MON/USD | 59.319 | 0.0082 | -0.49% | 0.40x |
| 9 | NEAR/USD | 58.813 | 2.2462 | +0.29% | 0.89x |
| 10 | ETH/USD | 57.711 | 1441.06 | +0.29% | 1.94x |
| 11 | XDG/USD | 57.073 | 0.0459093 | +0.14% | 3.04x |
| 12 | PEPE/USD | 49.655 | 3.776e-06 | +0.16% | 6.44x |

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

- Persisted scans: 4583; predictions: 44865; observations: 2769723.
- Matured sampled outcomes across 1/6/24/48h: 134263; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50282023967 · **Generation:** 4583 · **Legacy run:** 50282023967
**Main quote time:** 2026-12-18T11:11:07.203208+00:00 · **Legacy report time:** 2026-12-18T11:11:33.354991+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0459093 | 72.80 | +0.14% | 3.04x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.59815 | 72.27 | +0.12% | 1.48x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | BLESS/USD ⭐ | 0.009905 | 68.70 | +0.27% | 1.14x | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |
| 4 | ETH/USD ⭐ | 1441.06 | 68.61 | +0.29% | 1.94x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 5 | ICNT/USD | 0.4817 | 67.27 | +2.34% | 0.55x | MODERATE 49/100 | EXTREME 87/100 | Do nothing |
| 6 | DRV/USD | 0.3476 | 66.75 | -0.59% | 0.69x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 7 | PEPE/USD | 3.776e-06 | 65.45 | +0.16% | 6.44x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | CC/USD | 0.07605 | 65.32 | +0.36% | 0.70x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD | 63.58 | 59.93 | +0.36% | 0.27x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 10 | NEAR/USD | 2.2462 | 59.13 | +0.29% | 0.89x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 11 | ALGO/USD | 0.10378 | 55.70 | +0.02% | 0.12x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | MON/USD | 0.0082 | 50.90 | -0.49% | 0.40x | WEAK 20/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD ⭐ | 0.009905 | 75.06 | +0.27% | 1.14x | 4453 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 2 | LINK/USD ⭐ | 7.59651 | 72.49 | +0.12% | 1.48x | 5871 | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0458996 | 65.68 | +0.14% | 3.04x | 8636 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1440.83 | 61.03 | +0.29% | 1.94x | 55899 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XDG/USD, LINK/USD, BLESS/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
