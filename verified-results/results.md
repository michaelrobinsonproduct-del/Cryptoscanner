# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T07:03:09.387929+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46828994827
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 10b0a7df91064e7cad02351971888220406a73d1 (atomic ledger/results publication)
**Ledger generation:** 2697 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00928 | 114.368 | 74.368 | +7.66% | +8.11% | 17.98x | 21.6 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | QNT/USD | 148.37 | 73.482 | 57.805 | +3.47% | +0.14% | 3.99x | 8.1 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 397.8 | 70.527 | 70.229 | +2.48% | -0.39% | 1.23x | 4.3 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0594167 | 63.398 | 60.329 | +1.25% | +0.09% | 1.26x | 0.3 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRX/USD | 0.290408 | 62.109 | 47.135 | +0.74% | -0.01% | 3.48x | 1.1 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CT/USD | 0.149 | 61.295 | 59.109 | +10.78% | +1.31% | 0.56x | 33.9 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | XBT/USD | 59786.3 | 52.650 | 56.752 | +0.25% | -0.09% | 0.63x | 0.0 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SPX/USD | 0.2772 | 38.885 | 24.066 | +0.25% | -0.04% | 3.16x | 18.0 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | XAUT/USD | 3599.7 | 34.611 | 36.244 | +0.29% | -0.00% | 0.84x | 0.3 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | ME/USD | 0.03347 | 33.083 | 31.079 | +0.42% | +0.39% | 1.01x | 6.0 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | ZEUS/USD | 0.00526 | 24.828 | 57.331 | +4.37% | -5.80% | 0.25x | 19.0 | 2026-12-02T07:03:03.383847+00:00 | Not calibrated | WEAK 12/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 74.368 | 0.00928 | +8.11% | 17.98x |
| 2 | XMR/USD | 70.229 | 397.8 | -0.39% | 1.23x |
| 3 | XDG/USD | 60.329 | 0.0594167 | +0.09% | 1.26x |
| 4 | CT/USD | 59.109 | 0.149 | +1.31% | 0.56x |
| 5 | QNT/USD | 57.805 | 148.37 | +0.14% | 3.99x |
| 6 | ZEUS/USD | 57.331 | 0.00526 | -5.80% | 0.25x |
| 7 | XBT/USD | 56.752 | 59786.3 | -0.09% | 0.63x |
| 8 | TRX/USD | 47.135 | 0.290408 | -0.01% | 3.48x |
| 9 | XAUT/USD | 36.244 | 3599.7 | -0.00% | 0.84x |
| 10 | ME/USD | 31.079 | 0.03347 | +0.39% | 1.01x |
| 11 | SPX/USD | 24.066 | 0.2772 | -0.04% | 3.16x |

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

- Persisted scans: 2697; predictions: 24463; observations: 1635203.
- Matured sampled outcomes across 1/6/24/48h: 66446; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 286 (sampled only; not a success-rate estimate).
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

**Writer:** 46828994827 · **Generation:** 2697 · **Legacy run:** 46828994827
**Main quote time:** 2026-12-02T07:03:09.387929+00:00 · **Legacy report time:** 2026-12-02T07:04:20.245377+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00928 | 114.37 | +8.11% | 17.98x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | QNT/USD ⭐ | 148.37 | 73.48 | +0.14% | 3.99x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD | 397.8 | 70.53 | -0.39% | 1.23x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0594167 | 63.40 | +0.09% | 1.26x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 5 | TRX/USD | 0.290408 | 62.11 | -0.01% | 3.48x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 6 | CT/USD | 0.149 | 61.30 | +1.31% | 0.56x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 7 | XBT/USD | 59786.3 | 52.65 | -0.09% | 0.63x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SPX/USD | 0.2772 | 38.88 | -0.04% | 3.16x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |
| 9 | XAUT/USD | 3599.7 | 34.61 | -0.00% | 0.84x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | ME/USD | 0.03347 | 33.08 | +0.39% | 1.01x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 11 | ZEUS/USD | 0.00526 | 24.83 | -5.80% | 0.25x | WEAK 12/100 | EXTREME 91/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00933 | 92.14 | +8.11% | 17.98x | 8241 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | QNT/USD ⭐ | 148.35 | 81.93 | +0.14% | 3.99x | 5103 | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0593425 | 64.63 | +0.09% | 1.26x | 6413 | MODERATE 67/100 | HIGH 55/100 | Watch |
| 4 | SPACE/USD | 0.006232 | 48.35 | +0.74% | 1.22x | 4934 | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** MON/USD, QNT/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
