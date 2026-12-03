# Bioconductor packages metadata importer

This program is a metadata importer for Bioconductor packages. It provides a set of functions to import metadata from Bioconductor packages, including package information, citation information, and other package metadata. 

## Docker

CI builds and pushes `ghcr.io/inab/bioconductor-importer` when a tag `v<version>` is pushed or a GitHub Release is published (image tags `v<version>` and `latest`). The version lives in `pyproject.toml` (`project.version`) and must match the tag:

```sh
# after bumping project.version in pyproject.toml and committing
git tag v<version> && git push origin v<version>
```

Database parameters are **never** stored in the image. Keep them in a local `.env` (start from `.env.example`; it is git- and docker-ignored) and pass it at run time:

```sh
cp .env.example .env   # fill in MONGO_* values
docker run --rm --env-file .env ghcr.io/inab/bioconductor-importer:latest
# or
docker compose run --rm bioconductor-importer
```

Use `host.docker.internal` as `MONGO_HOST` to reach a MongoDB running on the Docker host.

## Set-up and Usage

1. Install dependencies 

    ```sh
    pip3 install -r requirements.txt
    ```

2. Execute the importer 

    ```sh
    python3 main.py -l=info 
    ``` 
- `-l` or `--loglevel` specifies the log level.


## Configuration

### Environment variables 

| Name             | Description | Default | Notes |
|------------------|-------------|---------|-------|

| Name             | Description | Default | Notes |
|------------------|-------------|---------|-------|
| MONGO_HOST       |  Host of database where output will be pushed |   `localhost`        |  |
| MONGO_PORT       |  Port of database where output will be pushed |   `27017`            |  |
| MONGO_USER       |  User of database where output will be pushed |            |  |
| MONGO_PASS   |  Password of database where output will be pushed |            |  |
| MONGO_AUTH_SRC  |  Authentication source of database where output will be pushed |   `admin`  |  |
| MONGO_DB         |  Name of database where output will be pushed |   `observatory`      |  |
| ALAMBIQUE |  Name of database where output will be pushed  |   `alambique`        |  |

