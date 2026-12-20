# Evaa protocol Observatory

## О проекте / токене

EVAA presents itself as a lending and liquidity protocol integrated with TON and Telegram. The EVAA token metadata describes EVAA as the protocol’s governance and utility token.

Краткое описание по указанным первичным источникам.

Источники (проверены 2026-11-27):

- <https://evaa.finance/>
- <https://tonapi.io/v2/jettons/0%3A4a31f8d7fdafddb0e2e6fa3bb1c95672b453fbfca2a7cc6bfa274d6419cef681>

Generated from https://github.com/Freebielife/TON-Observatory-Template.

Run python3 -m scripts.refresh_observatory; python3 build.py; python3 verify.py.
Publish index.html in TON Sites only after independent on-chain verification.
Initial snapshot refreshed on 2026-11-27. All sections refreshed successfully; trade history remains partial for the STON.fi pool, while DeDust history reached its available start point. The page marks history coverage as partial.
Only native TON swap pairs supported. Locks, staking and custom project NFT badges are configured through project.json and verified against TonAPI.
## Project links

- [Official website](https://evaa.finance)
- [Project Telegram channel](https://t.me/evaaprotocol)
- [X](https://twitter.com/evaaprotocol)
- [CoinMarketCap](https://coinmarketcap.com/currencies/evaa-protocol)
- [Telegram Mini App](https://t.me/EvaaAppBot)
- [TGE](https://tge.evaa.finance)

## Branding

The hero logo is embedded from the token metadata image. Section flag #030 (“three purple stripes”) is separately embedded from the selected TONecoFlags file. Neither requires a remote image at render time.

Foundation version: 1.3.0. Holders show 10, expandable to top 20.
`project.json` is the per-project specification. Contract/pool/precision changes require regenerating from the factory; do not reuse another token's snapshot.
Run `python3 build.py` for an atomic bundle and `build/report.json` size report.
No external fonts, scripts or images are needed to render the saved page. Fresh data checks and manual wallet lookups require network access.
Cloudflare dispatch registration and GitHub repository access remain separate deployment steps. No credentials go into HTML.

## Публикация из корня репозитория

Готовый файл для Resistance Tools / TON Storage: [`index.html`](index.html).
Исходники проекта сохранены в `site/`. Сборка из этой папки обновляет
её HTML и автоматически экспортирует в корень тот же `index.html` и
`data/snapshot.json`. Это соответствует адресам загрузчика свежих данных.

```bash
cd site
python3 build.py
python3 verify.py
```

Обновление запускается workflow `update-evaa.yml` вручную
или через существующий внешний планировщик с доступом к репозиторию.
Наличие workflow само по себе не подтверждает регистрацию в планировщике.


## Observatory V2 completion · 20 December 2026

The active project is under `site/`. See [release details and data limitations](site/docs/V2-20261220.md). The publication bundle exports its verified HTML and snapshots to the repository root.
