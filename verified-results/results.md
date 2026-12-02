# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T03:23:37.273739+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46801723455
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 18465445088ef35e24e593762f0ca65a73516c6e (atomic ledger/results publication)
**Ledger generation:** 2675 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 393.29 | 66.243 | 56.344 | +1.32% | +0.29% | 1.84x | 15.8 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | RE/USD | 0.21636 | 56.970 | 42.937 | +3.08% | +0.41% | 2.20x | 19.9 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | TRX/USD | 0.289381 | 56.361 | 45.833 | +0.38% | -0.04% | 2.07x | 0.0 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.0148 | 56.272 | 58.001 | +4.01% | +1.02% | 0.32x | 13.5 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | BERA/USD | 0.0823 | 52.529 | 55.690 | +4.31% | +0.49% | 0.44x | 12.2 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | LTC/USD | 43 | 50.862 | 51.133 | +0.42% | -0.16% | 1.05x | 2.3 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | W/USD | 0.009 | 48.839 | 34.836 | +0.80% | -0.20% | 3.54x | 5.5 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 2.9029 | 46.206 | 41.618 | +2.28% | +0.21% | 1.36x | 18.9 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TON/USD | 0.973 | 45.829 | 31.343 | +0.31% | -0.10% | 10.67x | 10.3 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | ATOM/USD | 1.1849 | 44.221 | 33.662 | +0.95% | -0.03% | 2.07x | 11.8 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | BASED/USD | 0.04441 | 41.427 | 42.071 | +2.71% | +0.20% | 0.83x | 15.8 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | CT/USD | 0.1352 | 30.915 | 30.831 | +0.52% | +0.00% | 1.01x | 7.4 | 2026-12-02T03:23:29.148067+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLFI/USD | 58.001 | 0.0148 | +1.02% | 0.32x |
| 2 | XMR/USD | 56.344 | 393.29 | +0.29% | 1.84x |
| 3 | BERA/USD | 55.690 | 0.0823 | +0.49% | 0.44x |
| 4 | LTC/USD | 51.133 | 43 | -0.16% | 1.05x |
| 5 | TRX/USD | 45.833 | 0.289381 | -0.04% | 2.07x |
| 6 | RE/USD | 42.937 | 0.21636 | +0.41% | 2.20x |
| 7 | BASED/USD | 42.071 | 0.04441 | +0.20% | 0.83x |
| 8 | PIEVERSE/USD | 41.618 | 2.9029 | +0.21% | 1.36x |
| 9 | W/USD | 34.836 | 0.009 | -0.20% | 3.54x |
| 10 | ATOM/USD | 33.662 | 1.1849 | -0.03% | 2.07x |
| 11 | TON/USD | 31.343 | 0.973 | -0.10% | 10.67x |
| 12 | CT/USD | 30.831 | 0.1352 | +0.00% | 1.01x |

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

- Persisted scans: 2675; predictions: 24217; observations: 1621761.
- Matured sampled outcomes across 1/6/24/48h: 65436; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 267 (sampled only; not a success-rate estimate).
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

**Writer:** 46801723455 · **Generation:** 2675 · **Legacy run:** 46801723455
**Main quote time:** 2026-12-02T03:23:37.273739+00:00 · **Legacy report time:** 2026-12-02T03:24:51.836760+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 393.29 | 66.24 | +0.29% | 1.84x | STRONG 83/100 | HIGH 61/100 | Consider small entry |
| 2 | RE/USD ⭐ | 0.21636 | 56.97 | +0.41% | 2.20x | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRX/USD | 0.289381 | 56.36 | -0.04% | 2.07x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 4 | WLFI/USD | 0.0148 | 56.27 | +1.02% | 0.32x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 5 | BERA/USD | 0.0823 | 52.53 | +0.49% | 0.44x | MODERATE 51/100 | EXTREME 88/100 | Do nothing |
| 6 | LTC/USD | 43 | 50.86 | -0.16% | 1.05x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | W/USD | 0.009 | 48.84 | -0.20% | 3.54x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 8 | PIEVERSE/USD ⭐ | 2.9029 | 46.21 | +0.21% | 1.36x | STRONG 73/100 | HIGH 66/100 | Watch |
| 9 | TON/USD | 0.973 | 45.83 | -0.10% | 10.67x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 10 | ATOM/USD | 1.1849 | 44.22 | -0.03% | 2.07x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 11 | BASED/USD | 0.04441 | 41.43 | +0.20% | 0.83x | MODERATE 46/100 | VERY_HIGH 80/100 | Watch |
| 12 | CT/USD | 0.1352 | 30.91 | +0.00% | 1.01x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02683 | 88.85 | +6.94% | 1.13x | 10057 | MODERATE 64/100 | EXTREME 94/100 | Do nothing |
| 2 | RE/USD ⭐ | 0.21636 | 60.28 | +0.41% | 2.20x | 1982 | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 3 | XMR/USD ⭐ | 393.79 | 58.62 | +0.29% | 1.84x | 10937 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 4 | PIEVERSE/USD ⭐ | 2.9 | 49.12 | +0.21% | 1.36x | 2148 | STRONG 75/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XMR/USD, RE/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
