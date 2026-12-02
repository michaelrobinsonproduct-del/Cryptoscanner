# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T09:33:33.283993+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46851519512
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 6c5e6441c2bda868f043eaf70086e07e71c24fcf (atomic ledger/results publication)
**Ledger generation:** 2710 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1670.79 | 72.603 | 58.821 | +0.55% | -0.24% | 5.29x | 0.1 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 59799.9 | 58.157 | 56.912 | +0.27% | -0.21% | 1.23x | 0.0 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1209 | 56.977 | 58.190 | +4.49% | -1.08% | 1.42x | 8.3 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 4 | QNT/USD | 149.88 | 55.965 | 67.353 | +4.52% | -0.94% | 0.33x | 6.0 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | LINK/USD | 8.93984 | 53.262 | 55.698 | +0.38% | -0.07% | 0.79x | 2.4 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | SUI/USD | 0.6711 | 52.065 | 56.633 | +0.57% | -0.47% | 0.78x | 1.5 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | CT/USD | 0.1459 | 51.687 | 65.903 | +8.48% | -1.75% | 0.46x | 20.6 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | WEAK 21/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0593211 | 50.150 | 60.203 | +1.09% | -0.39% | 0.19x | 0.3 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SENT/USD | 0.025851 | 50.030 | 33.979 | +0.80% | +0.21% | 4.90x | 5.0 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 3.1154 | 45.499 | 63.548 | +9.76% | -3.12% | 0.76x | 44.5 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.292553 | 44.790 | 49.130 | +1.48% | +0.11% | 0.51x | 1.1 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TAO/USD | 182.1091 | 43.887 | 52.752 | +0.26% | -0.50% | 0.37x | 5.2 | 2026-12-02T09:33:26.501829+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 67.353 | 149.88 | -0.94% | 0.33x |
| 2 | CT/USD | 65.903 | 0.1459 | -1.75% | 0.46x |
| 3 | PIEVERSE/USD | 63.548 | 3.1154 | -3.12% | 0.76x |
| 4 | XDG/USD | 60.203 | 0.0593211 | -0.39% | 0.19x |
| 5 | ETH/USD | 58.821 | 1670.79 | -0.24% | 5.29x |
| 6 | PONS/USD | 58.190 | 0.1209 | -1.08% | 1.42x |
| 7 | XBT/USD | 56.912 | 59799.9 | -0.21% | 1.23x |
| 8 | SUI/USD | 56.633 | 0.6711 | -0.47% | 0.78x |
| 9 | LINK/USD | 55.698 | 8.93984 | -0.07% | 0.79x |
| 10 | TAO/USD | 52.752 | 182.1091 | -0.50% | 0.37x |
| 11 | TRX/USD | 49.130 | 0.292553 | +0.11% | 0.51x |
| 12 | SENT/USD | 33.979 | 0.025851 | +0.21% | 4.90x |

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

- Persisted scans: 2710; predictions: 24617; observations: 1643146.
- Matured sampled outcomes across 1/6/24/48h: 67074; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 295 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46851519512 · **Generation:** 2710 · **Legacy run:** 46851519512
**Main quote time:** 2026-12-02T09:33:33.283993+00:00 · **Legacy report time:** 2026-12-02T09:34:47.513289+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1670.79 | 72.60 | -0.24% | 5.29x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 59799.9 | 58.16 | -0.21% | 1.23x | WEAK 39/100 | HIGH 68/100 | Watch |
| 3 | PONS/USD | 0.1209 | 56.98 | -1.08% | 1.42x | MODERATE 48/100 | VERY_HIGH 77/100 | Watch |
| 4 | QNT/USD | 149.88 | 55.97 | -0.94% | 0.33x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | LINK/USD | 8.93984 | 53.26 | -0.07% | 0.79x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | SUI/USD | 0.6711 | 52.06 | -0.47% | 0.78x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 7 | CT/USD | 0.1459 | 51.69 | -1.75% | 0.46x | WEAK 21/100 | EXTREME 100/100 | Do nothing |
| 8 | XDG/USD | 0.0593211 | 50.15 | -0.39% | 0.19x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SENT/USD | 0.025851 | 50.03 | +0.21% | 4.90x | STRONG 80/100 | HIGH 67/100 | Watch |
| 10 | PIEVERSE/USD | 3.1154 | 45.50 | -3.12% | 0.76x | WEAK 13/100 | EXTREME 94/100 | Do nothing |
| 11 | TRX/USD | 0.292553 | 44.79 | +0.11% | 0.51x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 12 | TAO/USD | 182.1091 | 43.89 | -0.50% | 0.37x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEUS/USD | 0.0052 | 80.00 | +6.13% | 6.60x | 19058 | STRONG 90/100 | VERY_HIGH 76/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
