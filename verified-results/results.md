# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T00:26:46.832397+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49184245547
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3e28d69df3809a03c2fabf8608ca63f21fb42ac8 (atomic ledger/results publication)
**Ledger generation:** 4054 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 57.94 | 79.185 | 60.353 | +0.89% | +0.77% | 3.23x | 1.7 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 729.69 | 75.575 | 60.673 | +1.13% | +0.78% | 2.10x | 4.5 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 47983 | 70.248 | 61.059 | +0.87% | +0.56% | 1.64x | 0.0 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.79249 | 68.370 | 61.607 | +0.95% | +0.65% | 1.35x | 0.1 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1483.5 | 66.528 | 61.808 | +0.98% | +0.71% | 1.12x | 0.1 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HYPE/USD | 61.68 | 59.040 | 56.810 | +0.37% | +0.41% | 1.02x | 1.6 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ADA/USD | 0.124471 | 57.680 | 39.778 | +0.63% | +0.58% | 4.10x | 4.4 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.5319 | 57.253 | 60.033 | +1.03% | +0.72% | 0.36x | 4.3 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.66e-06 | 54.193 | 42.818 | +1.13% | +0.80% | 1.74x | 2.7 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 10 | UNI/USD | 4.0032 | 51.722 | 50.452 | +1.20% | +0.87% | 0.69x | 4.5 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.562 | 45.090 | 38.215 | +1.02% | +0.70% | 1.34x | 1.8 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 12 | XLM/USD | 0.123851 | 38.662 | 43.533 | +0.49% | +0.19% | 0.42x | 4.2 | 2026-12-14T00:26:37.899913+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 61.808 | 1483.5 | +0.71% | 1.12x |
| 2 | XRP/USD | 61.607 | 0.79249 | +0.65% | 1.35x |
| 3 | XBT/USD | 61.059 | 47983 | +0.56% | 1.64x |
| 4 | ZEC/USD | 60.673 | 729.69 | +0.78% | 2.10x |
| 5 | SOL/USD | 60.353 | 57.94 | +0.77% | 3.23x |
| 6 | NEAR/USD | 60.033 | 2.5319 | +0.72% | 0.36x |
| 7 | HYPE/USD | 56.810 | 61.68 | +0.41% | 1.02x |
| 8 | UNI/USD | 50.452 | 4.0032 | +0.87% | 0.69x |
| 9 | XLM/USD | 43.533 | 0.123851 | +0.19% | 0.42x |
| 10 | PEPE/USD | 42.818 | 3.66e-06 | +0.80% | 1.74x |
| 11 | ADA/USD | 39.778 | 0.124471 | +0.58% | 4.10x |
| 12 | DOT/USD | 38.215 | 0.562 | +0.70% | 1.34x |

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

- Persisted scans: 4054; predictions: 38869; observations: 2452864.
- Matured sampled outcomes across 1/6/24/48h: 114751; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49184245547 · **Generation:** 4054 · **Legacy run:** 49184245547
**Main quote time:** 2026-12-14T00:26:46.832397+00:00 · **Legacy report time:** 2026-12-14T00:27:27.862859+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.94 | 79.18 | +0.77% | 3.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 729.69 | 75.57 | +0.78% | 2.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47983 | 70.25 | +0.56% | 1.64x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.79249 | 68.37 | +0.65% | 1.35x | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1483.5 | 66.53 | +0.71% | 1.12x | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD ⭐ | 61.68 | 59.04 | +0.41% | 1.02x | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | ADA/USD | 0.124471 | 57.68 | +0.58% | 4.10x | STRONG 84/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD | 2.5319 | 57.25 | +0.72% | 0.36x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD ⭐ | 3.66e-06 | 54.19 | +0.80% | 1.74x | STRONG 82/100 | HIGH 60/100 | Consider small entry |
| 10 | UNI/USD | 4.0032 | 51.72 | +0.87% | 0.69x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.562 | 45.09 | +0.70% | 1.34x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 12 | XLM/USD | 0.123851 | 38.66 | +0.19% | 0.42x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.88 | 68.25 | +0.77% | 3.23x | 25568 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47915.6 | 64.89 | +0.56% | 1.64x | 105266 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1481.35 | 64.43 | +0.71% | 1.12x | 29350 | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD ⭐ | 0.79187 | 63.57 | +0.65% | 1.35x | 14891 | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD ⭐ | 728.43 | 60.10 | +0.78% | 2.10x | 10062 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | PEPE/USD ⭐ | 3.661e-06 | 52.90 | +0.80% | 1.74x | 2439 | STRONG 81/100 | HIGH 60/100 | Consider small entry |
| 7 | TAO/USD | 149.2905 | 51.94 | +0.54% | 3.93x | 4149 | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD ⭐ | 61.67 | 51.11 | +0.41% | 1.02x | 8891 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD, ZEC/USD, XBT/USD, XRP/USD, ETH/USD, HYPE/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
