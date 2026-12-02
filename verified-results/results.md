# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T05:02:47.036936+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46813817925
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 10dea2cc9c49c2235ffef8f1e075dcb15922bec8 (atomic ledger/results publication)
**Ledger generation:** 2685 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CSPR/USD | 0.001762 | 76.197 | 58.084 | +3.97% | +0.62% | 2.89x | 1.1 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | STRONG 93/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 43.24 | 69.858 | 55.783 | +0.98% | -0.18% | 8.01x | 2.3 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6694 | 67.734 | 54.520 | +0.31% | -0.36% | 3.46x | 3.0 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEAQ/USD | 0.02435 | 65.230 | 55.711 | +4.15% | -1.10% | 5.01x | 8.2 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 5 | XMR/USD | 399.47 | 64.799 | 69.226 | +2.91% | -0.37% | 0.74x | 12.3 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | SOL/USD | 72.79 | 59.079 | 57.986 | +0.52% | -0.21% | 1.21x | 1.4 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0592487 | 54.528 | 59.541 | +0.97% | -0.04% | 0.52x | 0.2 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XBT/USD | 60127.3 | 51.816 | 60.755 | +0.82% | -0.17% | 0.19x | 0.0 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1673.68 | 50.535 | 60.038 | +0.72% | -0.21% | 0.15x | 0.1 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | LINK/USD | 8.96658 | 48.671 | 57.636 | +0.68% | -0.11% | 0.16x | 4.3 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.123713 | 46.812 | 52.466 | +0.26% | -0.39% | 0.63x | 0.1 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.290331 | 42.419 | 47.432 | +0.71% | -0.25% | 0.62x | 1.4 | 2026-12-02T05:02:38.321475+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 69.226 | 399.47 | -0.37% | 0.74x |
| 2 | XBT/USD | 60.755 | 60127.3 | -0.17% | 0.19x |
| 3 | ETH/USD | 60.038 | 1673.68 | -0.21% | 0.15x |
| 4 | XDG/USD | 59.541 | 0.0592487 | -0.04% | 0.52x |
| 5 | CSPR/USD | 58.084 | 0.001762 | +0.62% | 2.89x |
| 6 | SOL/USD | 57.986 | 72.79 | -0.21% | 1.21x |
| 7 | LINK/USD | 57.636 | 8.96658 | -0.11% | 0.16x |
| 8 | LTC/USD | 55.783 | 43.24 | -0.18% | 8.01x |
| 9 | PEAQ/USD | 55.711 | 0.02435 | -1.10% | 5.01x |
| 10 | SUI/USD | 54.520 | 0.6694 | -0.36% | 3.46x |
| 11 | XLM/USD | 52.466 | 0.123713 | -0.39% | 0.63x |
| 12 | TRX/USD | 47.432 | 0.290331 | -0.25% | 0.62x |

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

- Persisted scans: 2685; predictions: 24332; observations: 1627871.
- Matured sampled outcomes across 1/6/24/48h: 65890; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 276 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46813817925 · **Generation:** 2685 · **Legacy run:** 46813817925
**Main quote time:** 2026-12-02T05:02:47.036936+00:00 · **Legacy report time:** 2026-12-02T05:03:45.329939+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CSPR/USD ⭐ | 0.001762 | 76.20 | +0.62% | 2.89x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | LTC/USD | 43.24 | 69.86 | -0.18% | 8.01x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | SUI/USD | 0.6694 | 67.73 | -0.36% | 3.46x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | PEAQ/USD | 0.02435 | 65.23 | -1.10% | 5.01x | MODERATE 63/100 | VERY_HIGH 77/100 | Watch |
| 5 | XMR/USD | 399.47 | 64.80 | -0.37% | 0.74x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | SOL/USD | 72.79 | 59.08 | -0.21% | 1.21x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | XDG/USD | 0.0592487 | 54.53 | -0.04% | 0.52x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XBT/USD | 60127.3 | 51.82 | -0.17% | 0.19x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ETH/USD | 1673.68 | 50.54 | -0.21% | 0.15x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | LINK/USD | 8.96658 | 48.67 | -0.11% | 0.16x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XLM/USD | 0.123713 | 46.81 | -0.39% | 0.63x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.290331 | 42.42 | -0.25% | 0.62x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CSPR/USD ⭐ | 0.0017618 | 80.82 | +0.62% | 2.89x | 4341 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** CSPR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
