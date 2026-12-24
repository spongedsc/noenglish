# noenglish

Discord bot that removes all messages that contain any English words, written in Discord.py.

## How do I use it?

Make sure your bot has the message content intent and that it permissions to delete
messages in whatever server it's in.

### Container (recommended)

#### Linux

##### Setup

1. Clone the repo
2. Copy `.env.example` to `.env` and change what's needed
3. Install Podman (recommended) or Docker (you will be judged when the day comes)

##### Build

```sh
podman build -t noenglish .
```

or

```sh
docker build -t noenglish .
```

##### Run

```sh
podman run --env-file .env --rm noenglish
```

or

```sh
docker run --env-file .env --rm noenglish
```

#### macOS/Windows

##### Setup

1. Clone the repo
2. Copy `.env.example` to `.env` and change what's needed
3. Install Docker

##### Build

```sh
docker build -t noenglish .
```

##### Run

```sh
docker run --env-file .env --rm noenglish
```

### Bare

#### Linux/macOS

**VERY IMPORTANT NOTE**: From what I've read, macOS's word list is absolute dogshit, so use
the container method if you want optimal English detection.

##### Setup

1. Clone the repo
2. Copy `.env.example` to `.env` and change what's needed
3. Install `uv`

##### Run

```sh
uv run noenglish
```

#### Windows

**COMPLETELY UNSUPPORTED**. Use the container method.

## License?

MIT. Read the `LICENSE` file.

## I love you

thank ou
