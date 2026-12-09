# Individual Security Research and Labs

![Individual Security Research and Labs](assets/banner.svg)

**Ivan Blagoev · Fontys ICT**

This repository documents my individual web security research and Hack The Box practice. It includes a small local example to make the web caching research easier to review.

## Web caching security research

My research plan examines how cache behavior can expose unintended content and how teams can detect or mitigate that risk. The [research notes](docs/web-caching-research.md) describe the questions and scope recorded in the plan. The runnable companion demonstrates how an origin can declare different cache policies for public and private responses.

| Synthetic endpoint | Response header |
| --- | --- |
| `/public` | `Cache-Control: public, max-age=60` |
| `/private` | `Cache-Control: private, no-store` |

Both response headers were verified over HTTP. The example uses synthetic data and runs without a caching proxy.

```sh
python3 examples/cache-policy/server.py
```

Use the [demo instructions](examples/cache-policy/README.md) to check both routes from a second shell.

## Hack The Box

I completed NanoCorp and Overwatch. Each Windows lab has its own spoiler-free page with the official machine link and my reported completion status.

- [NanoCorp](docs/htb/nanocorp.md) — Hard, Windows
- [Overwatch](docs/htb/overwatch.md) — Medium, Windows
