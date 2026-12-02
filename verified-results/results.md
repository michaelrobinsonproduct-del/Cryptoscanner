# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T02:23:12.701575+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46794164273
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 28c287add0bd54a87ecf4a72ef4ab00e27b96a0a (atomic ledger/results publication)
**Ledger generation:** 2669 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRX/USD | 0.289313 | 60.063 | 45.589 | +0.36% | -0.11% | 7.94x | 1.0 | 2026-12-02T02:23:06.202071+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 2 | BASED/USD | 0.04501 | 56.202 | 49.655 | +4.09% | -0.77% | 2.04x | 20.0 | 2026-12-02T02:23:06.202071+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | XMR/USD | 389.62 | 49.882 | 50.216 | +0.37% | -0.18% | 1.06x | 14.7 | 2026-12-02T02:23:06.202071+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.0522 | 39.667 | 39.925 | +0.52% | +1.10% | 0.42x | 1.9 | 2026-12-02T02:23:06.202071+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CSPR/USD | 0.0017353 | 36.205 | 40.711 | +2.40% | -0.22% | 0.66x | 13.8 | 2026-12-02T02:23:06.202071+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | WLFI/USD | 0.01481 | 31.813 | 52.145 | +4.08% | -3.01% | 0.47x | 27.0 | 2026-12-02T02:23:06.202071+00:00 | Not calibrated | WEAK 11/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | PIEVERSE/USD | 2.8893 | 20.071 | 29.739 | +1.80% | -0.83% | 0.45x | 37.1 | 2026-12-02T02:23:06.202071+00:00 | Not calibrated | WEAK 0/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | ZEUS/USD | 0.00507 | -0.144 | 18.978 | +0.60% | -5.25% | 1.59x | 39.7 | 2026-12-02T02:23:06.202071+00:00 | Not calibrated | WEAK 5/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLFI/USD | 52.145 | 0.01481 | -3.01% | 0.47x |
| 2 | XMR/USD | 50.216 | 389.62 | -0.18% | 1.06x |
| 3 | BASED/USD | 49.655 | 0.04501 | -0.77% | 2.04x |
| 4 | TRX/USD | 45.589 | 0.289313 | -0.11% | 7.94x |
| 5 | CSPR/USD | 40.711 | 0.0017353 | -0.22% | 0.66x |
| 6 | NIGHT/USD | 39.925 | 0.0522 | +1.10% | 0.42x |
| 7 | PIEVERSE/USD | 29.739 | 2.8893 | -0.83% | 0.45x |
| 8 | ZEUS/USD | 18.978 | 0.00507 | -5.25% | 1.59x |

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

- Persisted scans: 2669; predictions: 24165; observations: 1618095.
- Matured sampled outcomes across 1/6/24/48h: 65194; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 262 (sampled only; not a success-rate estimate).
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

**Writer:** 46794164273 · **Generation:** 2669 · **Legacy run:** 46794164273
**Main quote time:** 2026-12-02T02:23:12.701575+00:00 · **Legacy report time:** 2026-12-02T02:24:11.365258+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD | 0.289313 | 60.06 | -0.11% | 7.94x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 2 | BASED/USD | 0.04501 | 56.20 | -0.77% | 2.04x | MODERATE 48/100 | EXTREME 85/100 | Do nothing |
| 3 | XMR/USD | 389.62 | 49.88 | -0.18% | 1.06x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | NIGHT/USD | 0.0522 | 39.67 | +1.10% | 0.42x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 5 | CSPR/USD | 0.0017353 | 36.21 | -0.22% | 0.66x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 6 | WLFI/USD | 0.01481 | 31.81 | -3.01% | 0.47x | WEAK 11/100 | EXTREME 92/100 | Do nothing |
| 7 | PIEVERSE/USD | 2.8893 | 20.07 | -0.83% | 0.45x | WEAK 0/100 | EXTREME 93/100 | Do nothing |
| 8 | ZEUS/USD | 0.00507 | -0.14 | -5.25% | 1.59x | WEAK 5/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
