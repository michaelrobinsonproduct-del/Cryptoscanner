# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T01:58:40.210630+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52658378893
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 20c28ef3905ac5fb648d5a9287488f6eb1ee2297 (atomic ledger/results publication)
**Ledger generation:** 5880 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZAMA/USD | 0.03257 | 91.387 | 72.704 | +5.95% | +0.84% | 2.45x | 3.1 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09362 | 79.627 | 76.817 | +4.51% | +0.83% | 0.87x | 11.8 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 48151.6 | 66.046 | 56.864 | +0.27% | -0.02% | 1.93x | 0.0 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 65.05 | 64.273 | 57.149 | +0.42% | -0.15% | 1.79x | 1.5 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003354 | 61.140 | 56.371 | +2.35% | +1.15% | 0.90x | 6.0 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 6 | VVV/USD | 36.266 | 61.065 | 62.877 | +1.72% | +1.00% | 0.32x | 8.3 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZEC/USD | 872.68 | 60.366 | 59.798 | +0.91% | -0.04% | 1.08x | 3.1 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04148 | 58.255 | 56.642 | +1.64% | -0.17% | 1.25x | 2.4 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | STRK/USD | 0.06069 | 54.340 | 62.946 | +3.43% | -0.41% | 0.34x | 13.2 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | NEAR/USD | 2.3121 | 51.815 | 62.631 | +1.43% | -0.88% | 0.36x | 4.8 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TAO/USD | 179.6744 | 51.117 | 59.808 | +1.43% | -0.45% | 0.36x | 10.5 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | LIGHTER/USD | 2.205 | 49.797 | 33.662 | +0.27% | +0.23% | 3.07x | 13.6 | 2026-12-30T01:58:33.697353+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 76.817 | 0.09362 | +0.83% | 0.87x |
| 2 | ZAMA/USD | 72.704 | 0.03257 | +0.84% | 2.45x |
| 3 | STRK/USD | 62.946 | 0.06069 | -0.41% | 0.34x |
| 4 | VVV/USD | 62.877 | 36.266 | +1.00% | 0.32x |
| 5 | NEAR/USD | 62.631 | 2.3121 | -0.88% | 0.36x |
| 6 | TAO/USD | 59.808 | 179.6744 | -0.45% | 0.36x |
| 7 | ZEC/USD | 59.798 | 872.68 | -0.04% | 1.08x |
| 8 | HYPE/USD | 57.149 | 65.05 | -0.15% | 1.79x |
| 9 | XBT/USD | 56.864 | 48151.6 | -0.02% | 1.93x |
| 10 | NIGHT/USD | 56.642 | 0.04148 | -0.17% | 1.25x |
| 11 | PENGU/USD | 56.371 | 0.003354 | +1.15% | 0.90x |
| 12 | LIGHTER/USD | 33.662 | 2.205 | +0.23% | 3.07x |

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

- Persisted scans: 5880; predictions: 56594; observations: 3550983.
- Matured sampled outcomes across 1/6/24/48h: 172420; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1155 (sampled only; not a success-rate estimate).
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

**Writer:** 52658378893 · **Generation:** 5880 · **Legacy run:** 52658378893
**Main quote time:** 2026-12-30T01:58:40.210630+00:00 · **Legacy report time:** 2026-12-30T01:59:17.016972+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.03257 | 91.39 | +0.84% | 2.45x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | CC/USD | 0.09362 | 79.63 | +0.83% | 0.87x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 48151.6 | 66.05 | -0.02% | 1.93x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 65.05 | 64.27 | -0.15% | 1.79x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | PENGU/USD | 0.003354 | 61.14 | +1.15% | 0.90x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 6 | VVV/USD | 36.266 | 61.06 | +1.00% | 0.32x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZEC/USD | 872.68 | 60.37 | -0.04% | 1.08x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | NIGHT/USD | 0.04148 | 58.26 | -0.17% | 1.25x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | STRK/USD | 0.06069 | 54.34 | -0.41% | 0.34x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | NEAR/USD | 2.3121 | 51.81 | -0.88% | 0.36x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TAO/USD | 179.6744 | 51.12 | -0.45% | 0.36x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | LIGHTER/USD | 2.205 | 49.80 | +0.23% | 3.07x | STRONG 75/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.03259 | 88.72 | +0.84% | 2.45x | 3969 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
