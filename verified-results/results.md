# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T02:52:46.990928+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46797960754
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 566cb6e136cb77d288b45e24e3436265a880626e (atomic ledger/results publication)
**Ledger generation:** 2672 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLFI/USD | 0.01488 | 81.100 | 62.041 | +4.57% | +0.81% | 3.25x | 13.4 | 2026-12-02T02:52:39.937656+00:00 | Not calibrated | STRONG 91/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 391.68 | 76.463 | 58.776 | +0.90% | +0.54% | 3.17x | 5.1 | 2026-12-02T02:52:39.937656+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0588593 | 60.483 | 55.860 | +0.30% | +0.30% | 1.31x | 0.0 | 2026-12-02T02:52:39.937656+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 43.04 | 48.493 | 50.665 | +0.51% | +0.47% | 0.55x | 4.7 | 2026-12-02T02:52:39.937656+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | BASED/USD | 0.04484 | 37.850 | 46.830 | +3.70% | -0.80% | 0.50x | 20.2 | 2026-12-02T02:52:39.937656+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.289155 | 36.996 | 44.503 | +0.31% | -0.01% | 0.25x | 2.0 | 2026-12-02T02:52:39.937656+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLFI/USD | 62.041 | 0.01488 | +0.81% | 3.25x |
| 2 | XMR/USD | 58.776 | 391.68 | +0.54% | 3.17x |
| 3 | XDG/USD | 55.860 | 0.0588593 | +0.30% | 1.31x |
| 4 | LTC/USD | 50.665 | 43.04 | +0.47% | 0.55x |
| 5 | BASED/USD | 46.830 | 0.04484 | -0.80% | 0.50x |
| 6 | TRX/USD | 44.503 | 0.289155 | -0.01% | 0.25x |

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

- Persisted scans: 2672; predictions: 24188; observations: 1619928.
- Matured sampled outcomes across 1/6/24/48h: 65310; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 266 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 18; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46797960754 · **Generation:** 2672 · **Legacy run:** 46797960754
**Main quote time:** 2026-12-02T02:52:46.990928+00:00 · **Legacy report time:** 2026-12-02T02:53:46.212103+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.01488 | 81.10 | +0.81% | 3.25x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 391.68 | 76.46 | +0.54% | 3.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0588593 | 60.48 | +0.30% | 1.31x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD | 43.04 | 48.49 | +0.47% | 0.55x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 5 | BASED/USD | 0.04484 | 37.85 | -0.80% | 0.50x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 6 | TRX/USD | 0.289155 | 37.00 | -0.01% | 0.25x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.01488 | 84.49 | +0.81% | 3.25x | 8229 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 391.56 | 71.58 | +0.54% | 3.17x | 10783 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD | 8.91749 | 57.48 | +0.27% | 45.24x | 6763 | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.058767 | 53.78 | +0.30% | 1.31x | 6835 | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | BNB/USD | 566.28 | 46.72 | +0.50% | 3.40x | 3577 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** WLFI/USD, XMR/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
