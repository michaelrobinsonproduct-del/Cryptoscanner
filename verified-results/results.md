# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T08:37:29.673395+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50010577514
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 085de373a54c172b08dbe810900777728b49a948 (atomic ledger/results publication)
**Ledger generation:** 4475 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.40206 | 112.419 | 96.161 | +6.41% | +0.25% | 10.12x | 7.5 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 158.5989 | 104.359 | 88.530 | +4.88% | +0.17% | 2.82x | 0.0 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5521 | 85.500 | 87.573 | +4.78% | +0.25% | 0.67x | 1.8 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 56.32 | 81.124 | 82.164 | +4.01% | -0.16% | 0.98x | 1.8 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XLM/USD | 0.11734 | 80.707 | 78.591 | +3.46% | -0.15% | 1.29x | 1.2 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.75639 | 80.169 | 77.008 | +3.23% | -0.38% | 1.51x | 1.2 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | FARTCOIN/USD | 0.06771 | 78.649 | 81.132 | +7.73% | +0.07% | 0.71x | 10.3 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ETH/USD | 1407.81 | 78.311 | 80.207 | +3.61% | -0.12% | 0.87x | 0.1 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ADA/USD | 0.12538 | 76.034 | 80.049 | +4.09% | -0.39% | 0.79x | 7.2 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 45153.3 | 75.381 | 73.649 | +2.67% | -0.14% | 1.24x | 0.0 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.3045 | 74.555 | 67.555 | +2.04% | -0.06% | 1.73x | 3.5 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5586 | 68.139 | 72.567 | +4.67% | +0.23% | 0.44x | 3.6 | 2026-12-17T08:37:21.880362+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 96.161 | 7.40206 | +0.25% | 10.12x |
| 2 | TAO/USD | 88.530 | 158.5989 | +0.17% | 2.82x |
| 3 | SUI/USD | 87.573 | 0.5521 | +0.25% | 0.67x |
| 4 | SOL/USD | 82.164 | 56.32 | -0.16% | 0.98x |
| 5 | FARTCOIN/USD | 81.132 | 0.06771 | +0.07% | 0.71x |
| 6 | ETH/USD | 80.207 | 1407.81 | -0.12% | 0.87x |
| 7 | ADA/USD | 80.049 | 0.12538 | -0.39% | 0.79x |
| 8 | XLM/USD | 78.591 | 0.11734 | -0.15% | 1.29x |
| 9 | XRP/USD | 77.008 | 0.75639 | -0.38% | 1.51x |
| 10 | XBT/USD | 73.649 | 45153.3 | -0.14% | 1.24x |
| 11 | DOT/USD | 72.567 | 0.5586 | +0.23% | 0.44x |
| 12 | NEAR/USD | 67.555 | 2.3045 | -0.06% | 1.73x |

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

- Persisted scans: 4475; predictions: 43572; observations: 2705128.
- Matured sampled outcomes across 1/6/24/48h: 128463; gap abstentions: 40959. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50010577514 · **Generation:** 4475 · **Legacy run:** 50010577514
**Main quote time:** 2026-12-17T08:37:29.673395+00:00 · **Legacy report time:** 2026-12-17T08:38:08.139936+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.40206 | 112.42 | +0.25% | 10.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 158.5989 | 104.36 | +0.17% | 2.82x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.5521 | 85.50 | +0.25% | 0.67x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 56.32 | 81.12 | -0.16% | 0.98x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | XLM/USD | 0.11734 | 80.71 | -0.15% | 1.29x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.75639 | 80.17 | -0.38% | 1.51x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | FARTCOIN/USD | 0.06771 | 78.65 | +0.07% | 0.71x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 8 | ETH/USD | 1407.81 | 78.31 | -0.12% | 0.87x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | ADA/USD | 0.12538 | 76.03 | -0.39% | 0.79x | WEAK 43/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 45153.3 | 75.38 | -0.14% | 1.24x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 11 | NEAR/USD | 2.3045 | 74.56 | -0.06% | 1.73x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 12 | DOT/USD | 0.5586 | 68.14 | +0.23% | 0.44x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.41161 | 100.00 | +0.25% | 10.12x | 7644 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 158.5988 | 93.53 | +0.17% | 2.82x | 7984 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
