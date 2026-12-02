# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T00:03:18.544612+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46774878063
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** cf625c4a2e18222b116fcc3b895d4904864c3ae3 (atomic ledger/results publication)
**Ledger generation:** 2655 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.9 | 51.420 | 56.124 | +0.27% | +0.25% | 0.40x | 1.5 | 2026-12-02T00:03:13.086722+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002883 | 50.704 | 61.371 | +2.85% | -0.21% | 0.04x | 10.4 | 2026-12-02T00:03:13.086722+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | QNT/USD | 143.87 | 32.022 | 36.935 | +0.33% | -0.08% | 0.55x | 5.6 | 2026-12-02T00:03:13.086722+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | TIA/USD | 0.3314 | 26.558 | 28.550 | +0.27% | -0.18% | 0.89x | 9.1 | 2026-12-02T00:03:13.086722+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | XCN/USD | 0.002986 | 14.837 | 19.620 | +1.19% | +0.03% | 0.50x | 43.7 | 2026-12-02T00:03:13.086722+00:00 | Not calibrated | WEAK 12/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 61.371 | 0.002883 | -0.21% | 0.04x |
| 2 | HYPE/USD | 56.124 | 67.9 | +0.25% | 0.40x |
| 3 | QNT/USD | 36.935 | 143.87 | -0.08% | 0.55x |
| 4 | TIA/USD | 28.550 | 0.3314 | -0.18% | 0.89x |
| 5 | XCN/USD | 19.620 | 0.002986 | +0.03% | 0.50x |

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

- Persisted scans: 2655; predictions: 24049; observations: 1609541.
- Matured sampled outcomes across 1/6/24/48h: 64665; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 258 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46774878063 · **Generation:** 2655 · **Legacy run:** 46774878063
**Main quote time:** 2026-12-02T00:03:18.544612+00:00 · **Legacy report time:** 2026-12-02T00:04:28.762752+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 67.9 | 51.42 | +0.25% | 0.40x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 2 | PUMP/USD | 0.002883 | 50.70 | -0.21% | 0.04x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | QNT/USD | 143.87 | 32.02 | -0.08% | 0.55x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | TIA/USD | 0.3314 | 26.56 | -0.18% | 0.89x | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | XCN/USD | 0.002986 | 14.84 | +0.03% | 0.50x | WEAK 12/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 59744 | 57.21 | +0.20% | 1.62x | 161397 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 24.969 | 46.12 | +1.41% | 2.73x | 7866 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
