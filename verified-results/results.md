# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T07:05:49.942124+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53262864572
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cd115629fdd8eb09fc535cc6f402059d5fa9ed2c (atomic ledger/results publication)
**Ledger generation:** 6226 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00917 | 66.937 | 52.673 | +4.09% | +0.88% | 1.98x | 21.8 | 2027-01-02T07:05:46.089363+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | STRK/USD | 0.07577 | 61.578 | 72.486 | +3.79% | -1.08% | 0.45x | 17.1 | 2027-01-02T07:05:46.089363+00:00 | Not calibrated | WEAK 31/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | TAO/USD | 146.3638 | 55.252 | 59.831 | +1.27% | -0.24% | 0.66x | 8.1 | 2027-01-02T07:05:46.089363+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.088898 | 53.353 | 35.196 | +0.46% | +0.63% | 15.40x | 5.4 | 2027-01-02T07:05:46.089363+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.75975 | 49.706 | 45.955 | +1.25% | +0.63% | 1.06x | 15.5 | 2027-01-02T07:05:46.089363+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04109 | 28.489 | 35.058 | +0.81% | +0.12% | 0.28x | 14.6 | 2027-01-02T07:05:46.089363+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 72.486 | 0.07577 | -1.08% | 0.45x |
| 2 | TAO/USD | 59.831 | 146.3638 | -0.24% | 0.66x |
| 3 | MON/USD | 52.673 | 0.00917 | +0.88% | 1.98x |
| 4 | DGAI/USD | 45.955 | 0.75975 | +0.63% | 1.06x |
| 5 | CAP/USD | 35.196 | 0.088898 | +0.63% | 15.40x |
| 6 | NIGHT/USD | 35.058 | 0.04109 | +0.12% | 0.28x |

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

- Persisted scans: 6226; predictions: 60345; observations: 3760395.
- Matured sampled outcomes across 1/6/24/48h: 188854; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53262864572 · **Generation:** 6226 · **Legacy run:** 53262864572
**Main quote time:** 2027-01-02T07:05:49.942124+00:00 · **Legacy report time:** 2027-01-02T07:06:32.291554+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00917 | 66.94 | +0.88% | 1.98x | STRONG 78/100 | VERY_HIGH 72/100 | Watch |
| 2 | STRK/USD | 0.07577 | 61.58 | -1.08% | 0.45x | WEAK 31/100 | EXTREME 86/100 | Do nothing |
| 3 | TAO/USD | 146.3638 | 55.25 | -0.24% | 0.66x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | CAP/USD ⭐ | 0.088898 | 53.35 | +0.63% | 15.40x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 5 | DGAI/USD ⭐ | 0.75975 | 49.71 | +0.63% | 1.06x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 6 | NIGHT/USD | 0.04109 | 28.49 | +0.12% | 0.28x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00917 | 79.59 | +0.88% | 1.98x | 3356 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.7597 | 48.02 | +0.63% | 1.06x | 40473 | MODERATE 64/100 | HIGH 68/100 | Watch |
| 3 | CAP/USD ⭐ | 0.08895 | 44.88 | +0.63% | 15.40x | 11120 | STRONG 87/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** MON/USD, CAP/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
