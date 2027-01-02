# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T00:21:38.667933+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53221463008
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ced3e75cc1a842725197005e3010fdfa7055cfe5 (atomic ledger/results publication)
**Ledger generation:** 6199 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FARTCOIN/USD | 0.06781 | 63.287 | 54.184 | +0.83% | +0.80% | 1.51x | 13.3 | 2027-01-02T00:21:36.462215+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZAMA/USD | 0.03648 | 48.028 | 35.992 | +1.02% | +0.61% | 1.90x | 8.2 | 2027-01-02T00:21:36.462215+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 3 | ACU/USD | 0.1085 | 38.430 | 29.289 | +0.93% | +0.18% | 1.82x | 18.5 | 2027-01-02T00:21:36.462215+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FARTCOIN/USD | 54.184 | 0.06781 | +0.80% | 1.51x |
| 2 | ZAMA/USD | 35.992 | 0.03648 | +0.61% | 1.90x |
| 3 | ACU/USD | 29.289 | 0.1085 | +0.18% | 1.82x |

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

- Persisted scans: 6199; predictions: 60253; observations: 3744033.
- Matured sampled outcomes across 1/6/24/48h: 187780; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53221463008 · **Generation:** 6199 · **Legacy run:** 53221463008
**Main quote time:** 2027-01-02T00:21:38.667933+00:00 · **Legacy report time:** 2027-01-02T00:22:24.638846+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD ⭐ | 0.06781 | 63.29 | +0.80% | 1.51x | STRONG 82/100 | HIGH 61/100 | Consider small entry |
| 2 | ZAMA/USD ⭐ | 0.03648 | 48.03 | +0.61% | 1.90x | STRONG 79/100 | HIGH 60/100 | Consider small entry |
| 3 | ACU/USD ⭐ | 0.1085 | 38.43 | +0.18% | 1.82x | MODERATE 59/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD ⭐ | 0.06768 | 49.12 | +0.80% | 1.51x | 7726 | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 2 | QNT/USD | 119.98 | 44.11 | +0.65% | 1.31x | 9766 | MODERATE 67/100 | HIGH 55/100 | Watch |
| 3 | ZAMA/USD ⭐ | 0.03647 | 41.14 | +0.61% | 1.90x | 2715 | STRONG 71/100 | HIGH 66/100 | Watch |
| 4 | ACU/USD ⭐ | 0.1085 | 38.20 | +0.18% | 1.82x | 5261 | MODERATE 59/100 | HIGH 66/100 | Watch |

**Same-run overlap:** FARTCOIN/USD, ZAMA/USD, ACU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
