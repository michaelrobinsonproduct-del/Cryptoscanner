# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T03:32:39.813558+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46802931778
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 4e2ef4cc89a5cfd774b18a811b05226c99fb97da (atomic ledger/results publication)
**Ledger generation:** 2676 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 393.11 | 67.771 | 47.334 | +1.27% | +1.09% | 2.51x | 33.1 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 2 | WLFI/USD | 0.01492 | 61.109 | 60.647 | +4.85% | +1.50% | 0.30x | 20.1 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | TRX/USD | 0.289246 | 59.653 | 44.831 | +0.34% | -0.04% | 2.70x | 1.3 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 42.96 | 51.796 | 50.491 | +0.33% | +0.09% | 1.08x | 2.3 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 5 | RE/USD | 0.21522 | 51.124 | 38.836 | +2.53% | -0.15% | 2.31x | 20.5 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | BERA/USD | 0.0827 | 48.920 | 53.232 | +4.82% | -0.36% | 0.75x | 24.2 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | WEAK 19/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | PIEVERSE/USD | 2.9142 | 45.720 | 42.181 | +2.67% | +0.51% | 1.10x | 23.4 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | ATOM/USD | 1.1837 | 43.675 | 32.085 | +0.84% | +0.25% | 2.03x | 13.5 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 9 | BASED/USD | 0.04418 | 31.047 | 33.758 | +2.17% | -0.72% | 1.09x | 24.9 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | WEAK 16/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | W/USD | 0.009 | 29.939 | 33.730 | +0.80% | -0.14% | 0.69x | 7.8 | 2026-12-02T03:32:34.263779+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLFI/USD | 60.647 | 0.01492 | +1.50% | 0.30x |
| 2 | BERA/USD | 53.232 | 0.0827 | -0.36% | 0.75x |
| 3 | LTC/USD | 50.491 | 42.96 | +0.09% | 1.08x |
| 4 | XMR/USD | 47.334 | 393.11 | +1.09% | 2.51x |
| 5 | TRX/USD | 44.831 | 0.289246 | -0.04% | 2.70x |
| 6 | PIEVERSE/USD | 42.181 | 2.9142 | +0.51% | 1.10x |
| 7 | RE/USD | 38.836 | 0.21522 | -0.15% | 2.31x |
| 8 | BASED/USD | 33.758 | 0.04418 | -0.72% | 1.09x |
| 9 | W/USD | 33.730 | 0.009 | -0.14% | 0.69x |
| 10 | ATOM/USD | 32.085 | 1.1837 | +0.25% | 2.03x |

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

- Persisted scans: 2676; predictions: 24227; observations: 1622372.
- Matured sampled outcomes across 1/6/24/48h: 65479; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 268 (sampled only; not a success-rate estimate).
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

**Writer:** 46802931778 · **Generation:** 2676 · **Legacy run:** 46802931778
**Main quote time:** 2026-12-02T03:32:39.813558+00:00 · **Legacy report time:** 2026-12-02T03:33:30.612118+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 393.11 | 67.77 | +1.09% | 2.51x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 2 | WLFI/USD | 0.01492 | 61.11 | +1.50% | 0.30x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 3 | TRX/USD | 0.289246 | 59.65 | -0.04% | 2.70x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD ⭐ | 42.96 | 51.80 | +0.09% | 1.08x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 5 | RE/USD | 0.21522 | 51.12 | -0.15% | 2.31x | MODERATE 46/100 | EXTREME 85/100 | Do nothing |
| 6 | BERA/USD | 0.0827 | 48.92 | -0.36% | 0.75x | WEAK 19/100 | EXTREME 92/100 | Do nothing |
| 7 | PIEVERSE/USD | 2.9142 | 45.72 | +0.51% | 1.10x | MODERATE 48/100 | VERY_HIGH 79/100 | Watch |
| 8 | ATOM/USD ⭐ | 1.1837 | 43.68 | +0.25% | 2.03x | STRONG 82/100 | HIGH 66/100 | Consider small entry |
| 9 | BASED/USD | 0.04418 | 31.05 | -0.72% | 1.09x | WEAK 16/100 | EXTREME 92/100 | Do nothing |
| 10 | W/USD | 0.009 | 29.94 | -0.14% | 0.69x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 392.27 | 58.97 | +1.09% | 2.51x | 11140 | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 43 | 49.64 | +0.09% | 1.08x | 11793 | MODERATE 60/100 | HIGH 62/100 | Watch |
| 3 | ATOM/USD ⭐ | 1.1857 | 39.00 | +0.25% | 2.03x | 2420 | STRONG 80/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XMR/USD, LTC/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
