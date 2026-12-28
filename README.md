# Semkov Gorodok blog

## About

[![Wagtail 7.3.1](https://img.shields.io/badge/wagtail-7.3.1-green.svg)](https://pypi.org/project/wagtail/)
[![Code style: ruff](https://img.shields.io/badge/ruff-enabled-informational?logo=ruff)](https://astral.sh/ruff)
[![License](https://img.shields.io/badge/license-BSD-blue.svg)](https://bitbucket.org/manti_by/semkov/raw/c61190bd891b532908a64fdbdb1cd53a7f259c87/LICENSE)

Author: Alexander Chaika <manti.by@gmail.com>

Source link: https://github.com/manti-by/semkov

Requirements: Python 3.14, PostgreSQL, Docker


## Setup development environment

1. Create and activate virtualenv

    ```shell
    virtualenv .venv
    source .venv/bin/activate
    ```

2. Clone sources and install pip packages

    ```shell
    git clone git@github.com:manti-by/semkov.git .
    pip install -r requirements.txt
    ```

3. Run migration and local dev server

    ```shell
    python manage.py migrate
    python manage.py runserver
    ```

**NOTICE**: Before pushing your changes, run the next commands

```shell
make django-check
make check
make test
```

## Run in production

To run app in production mode, clone repo, build image and run it

```shell
git clone git@github.com:manti-by/semkov.git .
make build
docker compose up -d
make migrate
make static
```
