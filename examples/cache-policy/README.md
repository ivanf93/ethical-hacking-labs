# Local cache-policy demo

This portfolio companion example illustrates defensive response headers discussed in the web caching case study. It uses synthetic responses and Python's standard library.

```sh
python3 examples/cache-policy/server.py
```

In another shell, run:

```sh
curl -i http://127.0.0.1:8080/public
curl -i http://127.0.0.1:8080/private
```

Expect `public, max-age=60` on the public response and `private, no-store` on the synthetic private response. The example demonstrates origin headers. It does not run a caching proxy. Stop it with Ctrl+C.
