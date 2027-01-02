# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T00:07:05.905388+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53219256873
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 647c7decdc03bffa69202360a8262e29ed506590 (atomic ledger/results publication)
**Ledger generation:** 6198 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 6.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 996.9 | 52.672 | 55.739 | +0.36% | +0.15% | 0.62x | 3.5 | 2027-01-02T00:07:04.094352+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZAMA/USD | 0.03621 | 44.709 | 25.117 | +0.28% | +0.92% | 7.75x | 19.3 | 2027-01-02T00:07:04.094352+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 3 | POPCAT/USD | 0.03031 | 41.087 | 37.119 | +1.13% | -1.27% | 2.03x | 13.2 | 2027-01-02T00:07:04.094352+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | ACU/USD | 0.1084 | 25.088 | 28.601 | +0.84% | +1.12% | 0.09x | 18.5 | 2027-01-02T00:07:04.094352+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 55.739 | 996.9 | +0.15% | 0.62x |
| 2 | POPCAT/USD | 37.119 | 0.03031 | -1.27% | 2.03x |
| 3 | ACU/USD | 28.601 | 0.1084 | +1.12% | 0.09x |
| 4 | ZAMA/USD | 25.117 | 0.03621 | +0.92% | 7.75x |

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

- Persisted scans: 6198; predictions: 60250; observations: 3743427.
- Matured sampled outcomes across 1/6/24/48h: 187736; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53219256873 · **Generation:** 6198 · **Legacy run:** 53219256873
**Main quote time:** 2027-01-02T00:07:05.905388+00:00 · **Legacy report time:** 2027-01-02T00:07:51.872958+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 996.9 | 52.67 | +0.15% | 0.62x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZAMA/USD ⭐ | 0.03621 | 44.71 | +0.92% | 7.75x | STRONG 82/100 | HIGH 66/100 | Consider small entry |
| 3 | POPCAT/USD | 0.03031 | 41.09 | -1.27% | 2.03x | MODERATE 46/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | ACU/USD | 0.1084 | 25.09 | +1.12% | 0.09x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD | 0.285223 | 48.41 | +0.10% | 4.23x | 5332 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD | 0.04083 | 40.40 | +0.32% | 1.42x | 5766 | MODERATE 65/100 | HIGH 60/100 | Watch |
| 3 | ZAMA/USD ⭐ | 0.03617 | 36.45 | +0.92% | 7.75x | 2671 | STRONG 78/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
