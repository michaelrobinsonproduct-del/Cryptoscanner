# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T02:32:53.660988+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46795442661
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 4351118353f26b5e12a822838ee48f0cc8d3c1c3 (atomic ledger/results publication)
**Ledger generation:** 2670 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRX/USD | 0.289265 | 59.396 | 44.959 | +0.34% | -0.11% | 4.12x | 1.7 | 2026-12-02T02:32:48.459316+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 2 | BASED/USD | 0.04512 | 55.758 | 51.520 | +4.35% | +0.38% | 1.23x | 19.9 | 2026-12-02T02:32:48.459316+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | WLFI/USD | 0.01479 | 39.655 | 54.539 | +3.94% | -2.27% | 0.65x | 20.3 | 2026-12-02T02:32:48.459316+00:00 | Not calibrated | WEAK 15/100 | EXTREME 92/100 | Do nothing | WATCH |
| 4 | CSPR/USD | 0.0017294 | 35.658 | 43.456 | +2.05% | -1.88% | 1.16x | 3.5 | 2026-12-02T02:32:48.459316+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 2.8617 | 30.386 | 28.759 | +0.82% | -1.91% | 2.12x | 25.2 | 2026-12-02T02:32:48.459316+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLFI/USD | 54.539 | 0.01479 | -2.27% | 0.65x |
| 2 | BASED/USD | 51.520 | 0.04512 | +0.38% | 1.23x |
| 3 | TRX/USD | 44.959 | 0.289265 | -0.11% | 4.12x |
| 4 | CSPR/USD | 43.456 | 0.0017294 | -1.88% | 1.16x |
| 5 | PIEVERSE/USD | 28.759 | 2.8617 | -1.91% | 2.12x |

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

- Persisted scans: 2670; predictions: 24170; observations: 1618706.
- Matured sampled outcomes across 1/6/24/48h: 65229; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 264 (sampled only; not a success-rate estimate).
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

**Writer:** 46795442661 · **Generation:** 2670 · **Legacy run:** 46795442661
**Main quote time:** 2026-12-02T02:32:53.660988+00:00 · **Legacy report time:** 2026-12-02T02:33:41.262496+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD | 0.289265 | 59.40 | -0.11% | 4.12x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 2 | BASED/USD ⭐ | 0.04512 | 55.76 | +0.38% | 1.23x | MODERATE 68/100 | VERY_HIGH 80/100 | Watch |
| 3 | WLFI/USD | 0.01479 | 39.66 | -2.27% | 0.65x | WEAK 15/100 | EXTREME 92/100 | Do nothing |
| 4 | CSPR/USD | 0.0017294 | 35.66 | -1.88% | 1.16x | WEAK 28/100 | VERY_HIGH 84/100 | Do nothing |
| 5 | PIEVERSE/USD | 2.8617 | 30.39 | -1.91% | 2.12x | WEAK 35/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD ⭐ | 0.04526 | 58.76 | +0.38% | 1.23x | 968 | MODERATE 69/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** BASED/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
