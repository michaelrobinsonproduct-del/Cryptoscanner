# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T07:32:12.319883+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52473209357
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91b7fa14273408034e964a63bb87bec806be403a (atomic ledger/results publication)
**Ledger generation:** 5772 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.973 | 71.996 | 74.224 | +3.42% | +0.32% | 0.62x | 9.5 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.0974 | 69.378 | 49.663 | +2.87% | +0.94% | 2.56x | 7.2 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Watch | WATCH |
| 3 | AKE/USD | 0.00041394 | 67.557 | 58.899 | +11.34% | -0.27% | 2.00x | 36.5 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | UNI/USD | 4.6589 | 54.876 | 40.795 | +0.47% | -0.18% | 22.44x | 8.4 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10904 | 49.688 | 54.917 | +2.28% | +0.00% | 0.48x | 11.9 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2229 | 48.967 | 55.796 | +0.76% | +0.03% | 0.30x | 8.1 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZAMA/USD | 0.02987 | 40.691 | 51.634 | +3.21% | -0.43% | 0.12x | 3.4 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | HBAR/USD | 0.04596 | 40.070 | 44.245 | +1.14% | -0.11% | 0.64x | 8.7 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.62643 | 36.577 | 45.566 | +0.60% | -0.29% | 0.24x | 5.3 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.286103 | 34.149 | 41.547 | +0.64% | +0.02% | 0.25x | 0.8 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ICP/USD | 1.414 | 29.212 | 32.809 | +0.43% | +0.00% | 0.64x | 7.1 | 2026-12-29T07:32:03.879446+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 74.224 | 37.973 | +0.32% | 0.62x |
| 2 | AKE/USD | 58.899 | 0.00041394 | -0.27% | 2.00x |
| 3 | NEAR/USD | 55.796 | 2.2229 | +0.03% | 0.30x |
| 4 | ALGO/USD | 54.917 | 0.10904 | +0.00% | 0.48x |
| 5 | ZAMA/USD | 51.634 | 0.02987 | -0.43% | 0.12x |
| 6 | TRUST/USD | 49.663 | 0.0974 | +0.94% | 2.56x |
| 7 | LINK/USD | 45.566 | 7.62643 | -0.29% | 0.24x |
| 8 | HBAR/USD | 44.245 | 0.04596 | -0.11% | 0.64x |
| 9 | TRX/USD | 41.547 | 0.286103 | +0.02% | 0.25x |
| 10 | UNI/USD | 40.795 | 4.6589 | -0.18% | 22.44x |
| 11 | ICP/USD | 32.809 | 1.414 | +0.00% | 0.64x |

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

- Persisted scans: 5772; predictions: 55370; observations: 3485680.
- Matured sampled outcomes across 1/6/24/48h: 168569; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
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

**Writer:** 52473209357 · **Generation:** 5772 · **Legacy run:** 52473209357
**Main quote time:** 2026-12-29T07:32:12.319883+00:00 · **Legacy report time:** 2026-12-29T07:32:40.182681+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 37.973 | 72.00 | +0.32% | 0.62x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 2 | TRUST/USD ⭐ | 0.0974 | 69.38 | +0.94% | 2.56x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | AKE/USD | 0.00041394 | 67.56 | -0.27% | 2.00x | MODERATE 49/100 | VERY_HIGH 78/100 | Watch |
| 4 | UNI/USD | 4.6589 | 54.88 | -0.18% | 22.44x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD | 0.10904 | 49.69 | +0.00% | 0.48x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 6 | NEAR/USD | 2.2229 | 48.97 | +0.03% | 0.30x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZAMA/USD | 0.02987 | 40.69 | -0.43% | 0.12x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 8 | HBAR/USD | 0.04596 | 40.07 | -0.11% | 0.64x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LINK/USD | 7.62643 | 36.58 | -0.29% | 0.24x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.286103 | 34.15 | +0.02% | 0.25x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 11 | ICP/USD | 1.414 | 29.21 | +0.00% | 0.64x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.09734 | 71.38 | +0.94% | 2.56x | 5760 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
