# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T05:42:05.944954+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51732839805
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 23c1470a69a8ba4cb1cee9780ac93c711ab818a6 (atomic ledger/results publication)
**Ledger generation:** 5348 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.535 | 96.024 | 74.971 | +7.71% | +1.21% | 3.21x | 5.6 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03854 | 89.221 | 89.837 | +6.14% | +1.10% | 0.39x | 5.2 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1353 | 76.267 | 75.384 | +3.44% | +0.30% | 0.94x | 7.4 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 49691 | 71.529 | 62.220 | +1.03% | +0.13% | 1.87x | 0.0 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1573.53 | 64.844 | 60.854 | +0.84% | +0.20% | 1.30x | 0.1 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0504113 | 61.550 | 58.285 | +0.47% | +0.38% | 1.14x | 0.0 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | BNB/USD | 467.18 | 56.854 | 41.135 | +0.82% | +0.14% | 7.59x | 1.5 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SOL/USD | 61.61 | 56.102 | 58.993 | +0.69% | +0.11% | 0.65x | 1.6 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.81618 | 55.034 | 59.651 | +0.71% | +0.23% | 0.42x | 0.6 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CC/USD | 0.08443 | 54.321 | 51.428 | +2.34% | -0.32% | 1.45x | 1.2 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | MODERATE 47/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XLM/USD | 0.1202 | 53.183 | 52.087 | +0.28% | +0.10% | 1.06x | 1.6 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 12 | LINK/USD | 7.95293 | 49.453 | 55.989 | +0.39% | +0.25% | 0.22x | 1.7 | 2026-12-25T05:41:57.998817+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 89.837 | 0.03854 | +1.10% | 0.39x |
| 2 | ENA/USD | 75.384 | 0.1353 | +0.30% | 0.94x |
| 3 | ANTS/USD | 74.971 | 0.535 | +1.21% | 3.21x |
| 4 | XBT/USD | 62.220 | 49691 | +0.13% | 1.87x |
| 5 | ETH/USD | 60.854 | 1573.53 | +0.20% | 1.30x |
| 6 | XRP/USD | 59.651 | 0.81618 | +0.23% | 0.42x |
| 7 | SOL/USD | 58.993 | 61.61 | +0.11% | 0.65x |
| 8 | XDG/USD | 58.285 | 0.0504113 | +0.38% | 1.14x |
| 9 | LINK/USD | 55.989 | 7.95293 | +0.25% | 0.22x |
| 10 | XLM/USD | 52.087 | 0.1202 | +0.10% | 1.06x |
| 11 | CC/USD | 51.428 | 0.08443 | -0.32% | 1.45x |
| 12 | BNB/USD | 41.135 | 467.18 | +0.14% | 7.59x |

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

- Persisted scans: 5348; predictions: 51874; observations: 3229654.
- Matured sampled outcomes across 1/6/24/48h: 154213; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51732839805 · **Generation:** 5348 · **Legacy run:** 51732839805
**Main quote time:** 2026-12-25T05:42:05.944954+00:00 · **Legacy report time:** 2026-12-25T05:42:29.536202+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.535 | 96.02 | +1.21% | 3.21x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03854 | 89.22 | +1.10% | 0.39x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 3 | ENA/USD | 0.1353 | 76.27 | +0.30% | 0.94x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD ⭐ | 49691 | 71.53 | +0.13% | 1.87x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1573.53 | 64.84 | +0.20% | 1.30x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0504113 | 61.55 | +0.38% | 1.14x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | BNB/USD | 467.18 | 56.85 | +0.14% | 7.59x | STRONG 73/100 | HIGH 60/100 | Watch |
| 8 | SOL/USD | 61.61 | 56.10 | +0.11% | 0.65x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.81618 | 55.03 | +0.23% | 0.42x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | CC/USD | 0.08443 | 54.32 | -0.32% | 1.45x | MODERATE 47/100 | HIGH 66/100 | Watch |
| 11 | XLM/USD | 0.1202 | 53.18 | +0.10% | 1.06x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 12 | LINK/USD | 7.95293 | 49.45 | +0.25% | 0.22x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.535 | 87.08 | +1.21% | 3.21x | 6149 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 49680.8 | 67.96 | +0.13% | 1.87x | 170764 | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1573.72 | 61.11 | +0.20% | 1.30x | 53550 | MODERATE 66/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0503975 | 58.49 | +0.38% | 1.14x | 19003 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ANTS/USD, XBT/USD, ETH/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
