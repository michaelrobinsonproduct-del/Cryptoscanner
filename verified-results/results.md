# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T06:52:46.381390+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46827673051
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 3d34c33a1ff163a518ff16d3eb2b1021954d0825 (atomic ledger/results publication)
**Ledger generation:** 2696 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1666.14 | 70.768 | 56.861 | +0.27% | -0.11% | 2.44x | 0.1 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 397.37 | 66.156 | 64.038 | +2.37% | -0.21% | 1.32x | 15.1 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 3 | TRX/USD | 0.290354 | 62.563 | 47.690 | +0.72% | -0.03% | 3.53x | 0.0 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0592464 | 62.273 | 58.159 | +0.96% | -0.11% | 1.47x | 0.4 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | QNT/USD | 148.53 | 58.208 | 61.566 | +3.58% | +0.12% | 0.60x | 1.3 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CT/USD | 0.146 | 56.266 | 62.255 | +8.55% | -0.41% | 0.61x | 27.5 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | XBT/USD | 59833.5 | 53.253 | 57.306 | +0.33% | -0.01% | 0.60x | 0.0 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PEAQ/USD | 0.02416 | 43.578 | 47.940 | +3.34% | -0.12% | 0.63x | 12.4 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | WEAK 22/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3605.1 | 34.950 | 37.319 | +0.44% | +0.02% | 0.75x | 0.3 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | WEAK 37/100 | HIGH 67/100 | Watch | WATCH |
| 10 | WIF/USD | 0.1377 | 31.095 | 31.889 | +0.66% | -0.07% | 0.96x | 7.3 | 2026-12-02T06:52:39.950628+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 64.038 | 397.37 | -0.21% | 1.32x |
| 2 | CT/USD | 62.255 | 0.146 | -0.41% | 0.61x |
| 3 | QNT/USD | 61.566 | 148.53 | +0.12% | 0.60x |
| 4 | XDG/USD | 58.159 | 0.0592464 | -0.11% | 1.47x |
| 5 | XBT/USD | 57.306 | 59833.5 | -0.01% | 0.60x |
| 6 | ETH/USD | 56.861 | 1666.14 | -0.11% | 2.44x |
| 7 | PEAQ/USD | 47.940 | 0.02416 | -0.12% | 0.63x |
| 8 | TRX/USD | 47.690 | 0.290354 | -0.03% | 3.53x |
| 9 | XAUT/USD | 37.319 | 3605.1 | +0.02% | 0.75x |
| 10 | WIF/USD | 31.889 | 0.1377 | -0.07% | 0.96x |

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

- Persisted scans: 2696; predictions: 24452; observations: 1634592.
- Matured sampled outcomes across 1/6/24/48h: 66405; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 286 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46827673051 · **Generation:** 2696 · **Legacy run:** 46827673051
**Main quote time:** 2026-12-02T06:52:46.381390+00:00 · **Legacy report time:** 2026-12-02T06:53:44.110549+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1666.14 | 70.77 | -0.11% | 2.44x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD | 397.37 | 66.16 | -0.21% | 1.32x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 3 | TRX/USD | 0.290354 | 62.56 | -0.03% | 3.53x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD | 0.0592464 | 62.27 | -0.11% | 1.47x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | QNT/USD | 148.53 | 58.21 | +0.12% | 0.60x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 6 | CT/USD | 0.146 | 56.27 | -0.41% | 0.61x | WEAK 23/100 | EXTREME 100/100 | Do nothing |
| 7 | XBT/USD | 59833.5 | 53.25 | -0.01% | 0.60x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PEAQ/USD | 0.02416 | 43.58 | -0.12% | 0.63x | WEAK 22/100 | EXTREME 94/100 | Do nothing |
| 9 | XAUT/USD | 3605.1 | 34.95 | +0.02% | 0.75x | WEAK 37/100 | HIGH 67/100 | Watch |
| 10 | WIF/USD | 0.1377 | 31.09 | -0.07% | 0.96x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |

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
